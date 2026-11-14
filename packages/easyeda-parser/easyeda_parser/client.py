"""HTTP client for the EasyEDA component API."""

from __future__ import annotations

import logging
import re
import time
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from easyeda_parser.exceptions import ApiError

logger = logging.getLogger(__name__)

_LCSC_ID_PATTERN = re.compile(r"^C\d+$")

_COMPONENT_URL = "https://easyeda.com/api/products/{lcsc_id}/components?version=6.4.19.5"
_SVGS_URL = "https://easyeda.com/api/products/{lcsc_id}/svgs"
_STEP_URL = "https://modules.easyeda.com/qAxj6KHrDKw4blvCG8QJPs7Y/{uuid}"

_USER_AGENT = "lcsc2altium/0.1.0"
_RATE_LIMIT_DELAY = 0.6  # seconds between requests (~100/min budget)
_RATE_LIMIT_BACKOFF = 10.0  # seconds to wait on HTTP 429
_REQUEST_TIMEOUT = 30  # seconds


class EasyEdaClient:
    """Fetches component data and STEP models from the EasyEDA API.

    Uses ``requests.Session`` with an automatic retry adapter for transient
    failures (429, 500, 502, 503, 504).  Enforces rate limiting via
    ``time.sleep`` between consecutive requests.
    """

    def __init__(self) -> None:
        self._session = self._build_session()
        self._last_request_time: float = 0.0
        #: Count of network requests actually issued (incremented once per
        #: live GET in ``_rate_limit``). Lets bulk callers detect whether a
        #: part was served from cache (count unchanged) or hit the network,
        #: so they can pace only the live fetches.
        self.request_count: int = 0

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def fetch_component(self, lcsc_id: str) -> dict[str, Any]:
        """Fetch raw component data from the EasyEDA API.

        Args:
            lcsc_id: LCSC part number (e.g. ``"C2040"``).

        Returns:
            The ``result`` dict from the API response.

        Raises:
            ApiError: On invalid LCSC ID, HTTP errors, or API-level failures.
        """
        self._validate_lcsc_id(lcsc_id)
        url = _COMPONENT_URL.format(lcsc_id=lcsc_id)
        logger.info("Fetching component data for %s", lcsc_id)

        response = self._get(url)
        data = self._parse_json(response, lcsc_id)

        if not data.get("success"):
            code = data.get("code")
            if code == 404:
                raise ApiError(f"Part {lcsc_id} not found on LCSC/EasyEDA", status_code=404)
            raise ApiError(
                f"EasyEDA API returned failure for {lcsc_id}: code={code}",
                status_code=code,
            )

        result: dict[str, Any] | None = data.get("result")
        if result is None or not isinstance(result, dict):
            raise ApiError(f"Unexpected response structure for {lcsc_id}: 'result' is not a dict")

        return result

    def fetch_step_model(self, uuid: str) -> bytes:
        """Download a STEP model file by UUID and return its bytes.

        Args:
            uuid: The 3D model UUID extracted from SVGNODE data.

        Returns:
            The STEP file bytes.

        Raises:
            ApiError: On HTTP errors or empty responses.
        """
        url = _STEP_URL.format(uuid=uuid)
        logger.info("Downloading STEP model %s", uuid)

        self._rate_limit()
        try:
            response = self._session.get(url, timeout=_REQUEST_TIMEOUT)
            response.raise_for_status()
        except requests.ConnectionError as exc:
            raise ApiError(f"Connection error downloading STEP model {uuid}: {exc}") from exc
        except requests.Timeout as exc:
            raise ApiError(f"Timeout downloading STEP model {uuid}") from exc
        except requests.HTTPError as exc:
            raise ApiError(
                f"HTTP {response.status_code} downloading STEP model {uuid}",
                status_code=response.status_code,
            ) from exc

        if not response.content:
            raise ApiError(f"Empty STEP response for UUID {uuid}")

        logger.info("Fetched STEP model %s (%d bytes)", uuid, len(response.content))
        return response.content

    def fetch_svgs(self, lcsc_id: str) -> dict[str, str | None]:
        """Fetch EasyEDA's pre-rendered preview SVGs for a part.

        Returns ``{"symbol_svg": ..., "footprint_svg": ...}`` (either value may
        be ``None`` if that docType is absent). Mirrors ``fetch_component``'s
        request/parse path  -  same domain, same ``success``/``code`` envelope  -
        but ``result`` is a list of ``{docType, svg, ...}`` entries (docType 2 =
        symbol, 4 = footprint).

        Args:
            lcsc_id: LCSC part number (e.g. ``"C2040"``).

        Returns:
            ``{"symbol_svg": str | None, "footprint_svg": str | None}``.

        Raises:
            ApiError: On invalid LCSC ID, HTTP errors, API-level failure, or
                when the part returns neither a symbol nor a footprint SVG.
        """
        self._validate_lcsc_id(lcsc_id)
        url = _SVGS_URL.format(lcsc_id=lcsc_id)
        logger.info("Fetching preview SVGs for %s", lcsc_id)

        response = self._get(url)
        data = self._parse_json(response, lcsc_id)

        if not data.get("success"):
            code = data.get("code")
            if code == 404:
                raise ApiError(f"Part {lcsc_id} not found on LCSC/EasyEDA", status_code=404)
            raise ApiError(
                f"EasyEDA SVG API returned failure for {lcsc_id}: code={code}",
                status_code=code,
            )

        by_doctype = {
            entry.get("docType"): entry
            for entry in (data.get("result") or [])
            if isinstance(entry, dict)
        }
        symbol = by_doctype.get(2, {}).get("svg")
        footprint = by_doctype.get(4, {}).get("svg")
        if symbol is None and footprint is None:
            raise ApiError(f"No preview SVG available for {lcsc_id}")

        return {"symbol_svg": symbol, "footprint_svg": footprint}

    def close(self) -> None:
        """Close the underlying HTTP session."""
        self._session.close()

    def __enter__(self) -> EasyEdaClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    @staticmethod
    def _build_session() -> requests.Session:
        """Create a session with retry adapter for transient errors."""
        session = requests.Session()
        session.headers.update(
            {
                "User-Agent": _USER_AGENT,
                "Accept": "application/json",
            }
        )

        retry_strategy = Retry(
            total=3,
            backoff_factor=1.0,  # 1s, 2s, 4s
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"],
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        return session

    def _rate_limit(self) -> None:
        """Enforce minimum delay between consecutive requests.

        Every live network GET (component fetch and STEP download) funnels
        through here exactly once, so this is also where ``request_count``
        is bumped.
        """
        self.request_count += 1
        now = time.monotonic()
        elapsed = now - self._last_request_time
        if elapsed < _RATE_LIMIT_DELAY:
            delay = _RATE_LIMIT_DELAY - elapsed
            logger.debug("Rate limiting: sleeping %.2fs", delay)
            time.sleep(delay)
        self._last_request_time = time.monotonic()

    def _get(self, url: str) -> requests.Response:
        """Perform a rate-limited GET with 429 handling.

        The retry adapter handles most transient errors automatically.
        This method adds explicit 429 backoff on top of that for cases
        where the retry adapter's 429 handling is exhausted.
        """
        self._rate_limit()

        try:
            response = self._session.get(url, timeout=_REQUEST_TIMEOUT)
        except requests.ConnectionError as exc:
            raise ApiError(f"Connection error: {exc}") from exc
        except requests.Timeout as exc:
            raise ApiError(f"Request timed out: {exc}") from exc

        if response.status_code == 429:
            logger.warning("Rate limited (429). Backing off %.0fs", _RATE_LIMIT_BACKOFF)
            time.sleep(_RATE_LIMIT_BACKOFF)
            self._last_request_time = time.monotonic()
            try:
                response = self._session.get(url, timeout=_REQUEST_TIMEOUT)
            except requests.ConnectionError as exc:
                raise ApiError(f"Connection error after 429 backoff: {exc}") from exc
            except requests.Timeout as exc:
                raise ApiError(f"Request timed out after 429 backoff: {exc}") from exc

        if response.status_code >= 400:
            raise ApiError(
                f"HTTP {response.status_code} from {url}",
                status_code=response.status_code,
            )

        return response

    @staticmethod
    def _parse_json(response: requests.Response, lcsc_id: str) -> dict[str, Any]:
        """Parse JSON body, raising ApiError on decode failure."""
        try:
            return response.json()  # type: ignore[no-any-return]
        except ValueError as exc:
            raise ApiError(f"Invalid JSON in response for {lcsc_id}") from exc

    @staticmethod
    def _validate_lcsc_id(lcsc_id: str) -> None:
        """Validate that the ID looks like an LCSC part number."""
        if not _LCSC_ID_PATTERN.match(lcsc_id):
            raise ApiError(f"Invalid LCSC part number '{lcsc_id}': must match pattern C<digits> (e.g. C2040)")
