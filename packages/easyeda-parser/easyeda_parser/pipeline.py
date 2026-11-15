"""file_part: one LCSC id in, one seated ComponentData out. The EDA-neutral
pipeline both converters and the `parts` tool run (8/30).

Before this module each converter carried its own copy of the same steps
(lcsc2altium.Pipeline._prepare_component, lcsc2diptrace's
run_diptrace_pipeline) and they had drifted: only the Altium one asked
pcbparts.dev for category, description and manufacturer, so a part filed
through the DipTrace CLI carried EasyEDA's tags only. One function now:

    fetch (through the response cache) -> parse -> pcbparts enrichment
    -> STEP download -> seat_model_3d

`part.json` is ComponentData after this function; `seated` on the model
says the offset has been rewritten from the STEP.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from easyeda_parser import cache as cache_module
from easyeda_parser.cache import FileCache
from easyeda_parser.client import EasyEdaClient
from easyeda_parser.models import ComponentData
from easyeda_parser.parser import parse_component
from easyeda_parser.pcbparts_client import (
    PcbPartsClient,
    compose_metadata,
    resolve_manufacturer,
)
from easyeda_parser.step_downloader import StepDownloader
from easyeda_parser.utils import safe_filename, seat_model_3d

logger = logging.getLogger(__name__)


@dataclass
class FiledPart:
    component: ComponentData
    safe_name: str            # MPN-derived directory/file stem; the LCSC id when there is no MPN
    notes: list[str]          # every guess and fallback taken, for the caller to print


def _safe_name(component: ComponentData, lcsc_id: str) -> str:
    name = safe_filename(component.mpn or lcsc_id)
    return safe_filename(lcsc_id) if name == "unnamed" else name


def _pcbparts(pcbparts: PcbPartsClient, lcsc_id: str, cache: FileCache | None) -> dict[str, Any] | None:
    key = f"pcbparts_{lcsc_id}"
    if cache is not None:
        hit = cache.get(key)
        if hit is not None:
            return hit if hit else None
        data = pcbparts.fetch_part(lcsc_id)
        cache.put(key, data or {})
        return data
    return pcbparts.fetch_part(lcsc_id)


def file_part(lcsc_id: str, *, no_3d: bool = False, no_cache: bool = False, enrich: bool = True,
              client: EasyEdaClient | None = None) -> FiledPart:
    """Fetch, parse, enrich, download and seat one part.

    Raises ApiError, ParseError, EasyEdaError from the client and parser.
    A pcbparts.dev failure is a note, not an error; a STEP with no vertex
    geometry is a note and leaves the model unseated (offset z forced to 0).
    A caller filing many parts passes its own client (lcsc2altium --multi
    paces live fetches by client.request_count); it stays open.
    """
    notes: list[str] = []
    cache = None if no_cache else FileCache()
    if client is not None:
        return _file_part(client, lcsc_id, no_3d, no_cache, enrich, cache, notes)
    with EasyEdaClient() as own:
        return _file_part(own, lcsc_id, no_3d, no_cache, enrich, cache, notes)


def _file_part(client: EasyEdaClient, lcsc_id: str, no_3d: bool, no_cache: bool, enrich: bool,
               cache: FileCache | None, notes: list[str]) -> FiledPart:
    raw = cache_module.fetch_component(lcsc_id, lambda: client.fetch_component(lcsc_id), no_cache=no_cache)
    component = parse_component({"success": True, "code": 0, "result": raw})

    if enrich:
        with PcbPartsClient() as pcbparts:
            jlc = _pcbparts(pcbparts, lcsc_id, cache)
        if jlc is None:
            notes.append(f"pcbparts.dev had nothing for {lcsc_id}: "
                         "EasyEDA's category, description and manufacturer kept")
        category, description = compose_metadata(component.category, component.description, jlc)
        component.category = category
        component.description = description
        component.manufacturer = resolve_manufacturer(component.manufacturer, jlc)

    safe_name = _safe_name(component, lcsc_id)
    model = component.model_3d
    if not no_3d and model is not None and model.step_url:
        uuid = model.step_url.rsplit("/", 1)[-1]
        step_path = StepDownloader(client).download(lcsc_id, safe_name, uuid, no_cache=no_cache)
        if step_path is None:
            notes.append(f"STEP download failed for {lcsc_id}: no 3D model filed")
        else:
            model.step_file_path = str(step_path)
            if not seat_model_3d(model, Path(step_path).read_text(encoding="latin-1")):
                notes.append(f"STEP for {safe_name} has no vertex geometry: model left unseated, z offset 0")
    return FiledPart(component, safe_name, notes)
