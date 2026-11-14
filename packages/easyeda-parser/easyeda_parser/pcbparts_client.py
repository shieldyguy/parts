"""HTTP client for the pcbparts.dev MCP service.

Includes a description sanitiser: JLC's text contains characters (`℃`, `Ω`,
`±`, `µ`, etc.) that don't exist in Windows-1252 / ASCII, the encodings the
SchLib and IntLib `Parameters.bin` use. Unmapped characters become ``?`` in
the final IntLib, which both reads ugly and corrupts Altium's
description-keyword scanner. We translate the common offenders to ASCII
equivalents up-front.


pcbparts.dev exposes an HTTP MCP endpoint at https://pcbparts.dev/mcp that
mirrors JLCPCB's component metadata (description, category, manufacturer,
attributes). We use it as the source of JLC-sourced descriptions for parts
where EasyEDA's API leaves the description field empty (ICs, connectors,
non-passive parts in general).

This is a third-party hosted service. If it disappears or changes terms, the
graceful failure mode is "description fields go empty for non-passive parts"
 -  the rest of the pipeline (symbol, footprint, 3D model, IntLib packing) is
unaffected.

Protocol: plain HTTP POST with a JSON-RPC 2.0 body, response is wrapped in
text/event-stream framing (one ``data: {json}`` line per message). We POST
``method=tools/call`` with ``params={name: 'jlc_get_part', arguments:
{lcsc: <id>}}`` and parse the SSE wrapper to extract the tool result.
"""

from __future__ import annotations

import json
import logging
import time
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)

_MCP_URL = "https://pcbparts.dev/mcp"
_USER_AGENT = "lcsc2altium/0.1.0"
_RATE_LIMIT_DELAY = 0.5  # seconds between requests  -  courtesy throttle, not enforced
_REQUEST_TIMEOUT = 15  # seconds; pcbparts is fast (~0.3s typical)

# Translate common Unicode JLC writes into ASCII equivalents the SchLib's
# Windows-1252 encoding can represent. Anything not in this map and outside
# ASCII gets stripped (rather than turned into ``?``).
_UNICODE_TO_ASCII = {
    "℃": "C",      # ℃ degree celsius
    "℉": "F",      # ℉ degree fahrenheit
    "°": "deg",    # °
    "Ω": "ohm",    # Ω capital omega
    "ω": "ohm",    # ω lowercase omega (sometimes used)
    "±": "+/-",    # ±
    "µ": "u",      # µ micro
    "μ": "u",      # μ greek mu
    "≤": "<=",     # ≤
    "≥": ">=",     # ≥
    "≠": "!=",     # ≠
    "×": "x",      # ×
    "÷": "/",      # ÷
    "′": "'",      # ′ prime
    "″": '"',      # ″ double prime
    "‘": "'",      # ‘ left single quote
    "’": "'",      # ’ right single quote
    "“": '"',      # “
    "”": '"',      # ”
    "–": "-",      # – en dash
    " - ": "-",      #  -  em dash
    "·": "*",      # ·
    "…": "...",    # …
}


def sanitize_for_intlib(text: str) -> str:
    """Translate / strip Unicode so the result encodes cleanly to ASCII.

    Returns a string where every code point is < 0x80 (pure ASCII). The
    SchLib uses Windows-1252 and Parameters.bin uses ASCII; sticking to
    ASCII guarantees no mojibake on either path and keeps Altium's
    keyword scanner happy.
    """
    out_chars: list[str] = []
    for ch in text:
        if ord(ch) < 0x80:
            out_chars.append(ch)
            continue
        replacement = _UNICODE_TO_ASCII.get(ch)
        if replacement is not None:
            out_chars.append(replacement)
        # else: drop the character silently  -  better than ``?``.
    # Collapse runs of whitespace produced by the substitutions.
    return " ".join("".join(out_chars).split())


def compose_metadata(
    easyeda_category: str,
    easyeda_description: str,
    jlc_data: dict | None,
) -> tuple[str, str]:
    """Build (category, description) from EasyEDA + pcbparts sources.

    Precedence (EasyEDA tag wins per the no-synthesized-metadata rule):
      category = easyeda tag > pcbparts subcategory > pcbparts category
      body     = pcbparts description > easyeda description

    The final description is ``f"{category}. {body}"``  -  one category
    source plus one body source, so double-prefixing is impossible.
    Both return values are ``sanitize_for_intlib``-cleaned.
    """
    ee_cat = (easyeda_category or "").strip()
    ee_body = (easyeda_description or "").strip()
    jlc = jlc_data or {}
    jlc_subcat = (jlc.get("subcategory") or "").strip()
    jlc_cat = (jlc.get("category") or "").strip()
    jlc_body = (jlc.get("description") or "").strip()

    category = ee_cat or jlc_subcat or jlc_cat
    body = jlc_body or ee_body

    pieces = [p for p in (category, body) if p]
    description = ". ".join(pieces)
    return sanitize_for_intlib(category), sanitize_for_intlib(description)


def resolve_manufacturer(easyeda_manufacturer: str, jlc_data: dict | None) -> str:
    """Pick an ASCII-clean manufacturer name.

    EasyEDA's ``c_para`` Manufacturer is JLC data, but for some parts it is
    CJK (e.g. ``韩国韩荣``), which the SchLib's Windows-1252 parameter encoding
    renders as ``???`` in Altium. When the EasyEDA value is already ASCII we
    keep it verbatim (it is JLC's data); otherwise we prefer pcbparts/JLC's
    romanized manufacturer (also JLC-sourced, e.g. ``Korean Hroparts Elec``),
    falling back to the sanitised EasyEDA value  -  empty if nothing ASCII
    remains, which is better than ``???``.
    """
    ee = (easyeda_manufacturer or "").strip()
    if ee.isascii():
        return ee
    jlc_mfr = ((jlc_data or {}).get("manufacturer") or "").strip()
    if jlc_mfr:
        return sanitize_for_intlib(jlc_mfr)
    return sanitize_for_intlib(ee)


class PcbPartsClient:
    """Fetch JLC-sourced component metadata from pcbparts.dev.

    All failures (network, parse, HTTP, missing tool result) are absorbed and
    return ``None``. The caller is expected to gracefully fall back to whatever
    description it had before  -  never to abort the part on pcbparts failure.
    """

    def __init__(self) -> None:
        self._session = self._build_session()
        self._last_request_time: float = 0.0
        self._call_id: int = 0

    def __enter__(self) -> PcbPartsClient:
        return self

    def __exit__(self, *_: object) -> None:
        self._session.close()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def fetch_part(self, lcsc_id: str) -> dict[str, Any] | None:
        """Look up a part by LCSC ID. Returns ``None`` on any failure.

        On success, returns the ``jlc_get_part`` tool result (a dict with
        keys like ``mpn``, ``total``, ``results``).
        """
        return self._call_tool("jlc_get_part", {"lcsc": lcsc_id}, lcsc_id)

    def search_parts(self, query: str, limit: int = 25) -> list[dict[str, Any]]:
        """Free-text component search, highest-stock first, out-of-stock
        parts included.

        ``query`` is an MPN or natural language the way you'd type it into
        LCSC  -  ``"stm32g0"``, ``"10k 0603 1%"``, ``"usb-c receptacle"``.
        pcbparts parses it into parametric filters server-side. Each result
        dict carries ``lcsc``, ``model``, ``manufacturer``, ``package``,
        ``stock``, ``price``, ``library_type``, ``specs``.

        We deliberately use ``jlc_stock_check`` (live JLC API, ~1.2s) rather
        than the faster ``jlc_search`` (local DB, ~0.4s): the DB only indexes
        parts with stock >= 10, so ``jlc_search`` silently returns nothing for
        an out-of-stock MPN. That reads as "Footbridge has no footprint for
        this part" when the footprint is fine and only JLC's stock is zero  -
        and stock is not our concern, EasyEDA serves the symbol/footprint
        either way. ``min_stock=0`` keeps those parts; ``sort_by="quantity"``
        sinks them below the in-stock ones instead of hiding them.

        Note ``jlc_stock_check`` has no ``description`` field and no
        ``prefer_no_fee`` ordering (Basic/Preferred parts no longer float to
        the top)  -  neither is used by the results table.

        Never raises  -  returns ``[]`` on any failure. Search is a discovery
        convenience, not a hard pipeline dependency.
        """
        query = (query or "").strip()
        if not query:
            return []
        result = self._call_tool(
            "jlc_stock_check",
            {
                "query": query,
                "limit": limit,
                "min_stock": 0,
                "sort_by": "quantity",
            },
            query,
        )
        results = result.get("results") if isinstance(result, dict) else None
        return results if isinstance(results, list) else []

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _call_tool(
        self, tool_name: str, arguments: dict[str, Any], log_label: str
    ) -> dict[str, Any] | None:
        """POST one ``tools/call`` and return its parsed result dict.

        Shared by ``fetch_part`` and ``search_parts``. All failures (network,
        HTTP, decode, parse) are absorbed and return ``None``.
        """
        self._rate_limit()
        self._call_id += 1

        body = {
            "jsonrpc": "2.0",
            "id": self._call_id,
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments},
        }

        try:
            response = self._session.post(
                _MCP_URL,
                json=body,
                headers={
                    "Accept": "application/json, text/event-stream",
                    "User-Agent": _USER_AGENT,
                },
                timeout=_REQUEST_TIMEOUT,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            logger.debug(
                "pcbparts.dev %s failed for %s: %s", tool_name, log_label, exc
            )
            return None

        # Decode as UTF-8 explicitly. ``response.text`` uses requests'
        # auto-detected encoding which falls back to Latin-1 for
        # text/event-stream  -  that turns the JLC unicode (℃, Ω, ±, …) into
        # multi-character mojibake before we ever see it.
        try:
            raw = response.content.decode("utf-8")
        except UnicodeDecodeError:
            logger.debug("pcbparts.dev: non-UTF-8 response for %s", log_label)
            return None
        return self._extract_tool_result(raw, log_label)

    @staticmethod
    def _extract_tool_result(raw: str, lcsc_id: str) -> dict[str, Any] | None:
        """Strip the SSE wrapper and parse the JSON-RPC tool result.

        SSE format: ``event: message\\ndata: {jsonrpc-payload}\\n\\n``.
        The tool result lives at ``payload.result.content[0].text`` and is
        itself a JSON-encoded string.
        """
        data_lines = [line[6:] for line in raw.splitlines() if line.startswith("data: ")]
        if not data_lines:
            logger.debug("pcbparts.dev: no SSE data line for %s", lcsc_id)
            return None

        try:
            envelope = json.loads(data_lines[0])
            content = envelope["result"]["content"]
            if not content or content[0].get("type") != "text":
                return None
            inner = json.loads(content[0]["text"])
        except (KeyError, IndexError, ValueError, TypeError) as exc:
            logger.debug("pcbparts.dev: parse failure for %s: %s", lcsc_id, exc)
            return None

        if not isinstance(inner, dict):
            return None
        return inner

    def _rate_limit(self) -> None:
        """Sleep just enough to honor the throttle between consecutive calls."""
        elapsed = time.time() - self._last_request_time
        if elapsed < _RATE_LIMIT_DELAY:
            time.sleep(_RATE_LIMIT_DELAY - elapsed)
        self._last_request_time = time.time()

    @staticmethod
    def _build_session() -> requests.Session:
        session = requests.Session()
        retry = Retry(
            total=2,
            connect=2,
            read=2,
            backoff_factor=0.5,
            status_forcelist=(500, 502, 503, 504),
            allowed_methods=("POST",),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry)
        session.mount("https://", adapter)
        session.headers.update({"User-Agent": _USER_AGENT})
        return session
