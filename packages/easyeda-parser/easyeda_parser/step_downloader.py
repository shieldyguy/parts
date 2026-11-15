"""STEP file downloader, backed by the R2 cache."""

from __future__ import annotations

import logging
import tempfile
from pathlib import Path

from easyeda_parser import cache as cache_module
from easyeda_parser.client import EasyEdaClient
from easyeda_parser.exceptions import ApiError

logger = logging.getLogger(__name__)


class StepDownloader:
    """Downloads 3D STEP model files, transparently caching via R2.

    The .NET subprocess that builds Altium PcbLibs needs the STEP file
    on local disk, so this class always returns a ``Path``. Behind the
    scenes the bytes come from R2 when present and from the EasyEDA
    modules endpoint otherwise; either way they're written to a temp
    directory and the path is returned.

    Args:
        client: EasyEDA API client used for cache misses.
        step_dir: Directory to write STEP files into. Created on demand.
    """

    def __init__(self, client: EasyEdaClient, step_dir: Path | None = None) -> None:
        self._client = client
        self._step_dir = step_dir or Path(tempfile.gettempdir()) / "lcsc2altium_step"

    def download(
        self,
        lcsc_id: str,
        safe_mpn: str,
        uuid: str,
        no_cache: bool = False,
    ) -> Path | None:
        """Fetch a STEP model and return the local file path.

        Args:
            lcsc_id: LCSC part number — used for log correlation only.
            safe_mpn: Already-sanitized MPN (``safe_filename(component.mpn
                or lcsc_id)``). Drives the R2 cache key
                ``parts/<safe_mpn>/model.step`` so it stays aligned with
                the JSON cached by ``fetch_component``.
            uuid: The 3D model UUID from SVGNODE data.
            no_cache: If True, bypass the cache read but still write back
                on success.

        Returns:
            Path to the local STEP file, or ``None`` if the part has no
            model or the download failed.
        """
        if not uuid:
            logger.debug("No UUID provided, skipping STEP download")
            return None

        def _fetch_from_easyeda() -> bytes | None:
            try:
                return self._client.fetch_step_model(uuid)
            except ApiError as exc:
                logger.warning("Failed to download STEP model %s: %s", uuid, exc)
                return None

        data = cache_module.fetch_step(
            lcsc_id, safe_mpn, _fetch_from_easyeda, no_cache=no_cache
        )
        if data is None:
            return None

        self._step_dir.mkdir(parents=True, exist_ok=True)
        output_path = self._step_dir / f"{uuid}.step"
        output_path.write_bytes(data)
        return output_path
