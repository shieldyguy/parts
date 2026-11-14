"""Caches for API responses and downloaded assets.

Two cache layers live here:

* ``FileCache``  -  a small local-fs cache with TTL. Still used for
  ancillary lookups like ``pcbparts_*`` keys.
* Module-level ``fetch_component`` / ``fetch_step``  -  Cloudflare R2
  backed cache for raw EasyEDA component JSON and STEP binaries. This
  is the shared substrate that lets a part fetched on one machine
  (laptop, Railway) be served from any other. When the four R2 env
  vars are not set, both functions transparently fall through to
  ``fetch_fn`` with no caching, so tests and no-creds setups keep
  working unchanged.
"""

from __future__ import annotations

import json
import logging
import os
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

_DEFAULT_CACHE_DIR = Path(os.environ.get("EASYEDA_CACHE_DIR", str(Path.home() / ".cache" / "lcsc2altium")))
_DEFAULT_TTL_SECONDS = 7 * 24 * 60 * 60  # 7 days

# ---------------------------------------------------------------------------
# R2 cache (module-level, env-var driven)
# ---------------------------------------------------------------------------

_R2_BUCKET = os.environ.get("R2_BUCKET")
_R2_ACCOUNT_ID = os.environ.get("R2_ACCOUNT_ID")
_R2_ACCESS_KEY = os.environ.get("R2_ACCESS_KEY_ID")
_R2_SECRET_KEY = os.environ.get("R2_SECRET_ACCESS_KEY")
_R2_ENABLED = all([_R2_BUCKET, _R2_ACCOUNT_ID, _R2_ACCESS_KEY, _R2_SECRET_KEY])

_r2_client = (
    boto3.client(
        "s3",
        endpoint_url=f"https://{_R2_ACCOUNT_ID}.r2.cloudflarestorage.com",
        aws_access_key_id=_R2_ACCESS_KEY,
        aws_secret_access_key=_R2_SECRET_KEY,
        region_name="auto",
        config=Config(signature_version="s3v4"),
    )
    if _R2_ENABLED
    else None
)

_r2_status_logged = False


def _log_r2_status_once() -> None:
    """Log R2 enable/disable status the first time R2 is touched.

    Module-level imports happen before the CLI configures logging handlers,
    so an import-time log call would be silently dropped. Defer it to the
    first cache access  -  by then the CLI's StreamHandler is attached.
    """
    global _r2_status_logged
    if _r2_status_logged:
        return
    _r2_status_logged = True
    if _R2_ENABLED:
        logger.info("[cache] R2 enabled (bucket=%s)", _R2_BUCKET)
    else:
        # Surface this at INFO so production deploys don't silently lack a cache.
        logger.info(
            "[cache] R2 DISABLED  -  set R2_BUCKET, R2_ACCOUNT_ID, "
            "R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY to enable"
        )


def _r2_get(key: str) -> bytes | None:
    """Fetch bytes from R2; return None on 404, raise on other errors."""
    _log_r2_status_once()
    if not _R2_ENABLED:
        return None
    try:
        resp = _r2_client.get_object(Bucket=_R2_BUCKET, Key=key)  # type: ignore[union-attr]
        return resp["Body"].read()  # type: ignore[no-any-return]
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "")
        if code in ("404", "NoSuchKey"):
            return None
        raise


def _r2_put(key: str, data: bytes, content_type: str = "application/octet-stream") -> None:
    """Write bytes to R2 with an explicit Content-Type; no-op when R2 is disabled.

    Setting a real ``Content-Type`` makes objects preview-able in the
    Cloudflare dashboard and makes ``aws s3 cp`` / browser downloads
    behave correctly. Default is the safe binary fallback.
    """
    _log_r2_status_once()
    if not _R2_ENABLED:
        return
    _r2_client.put_object(  # type: ignore[union-attr]
        Bucket=_R2_BUCKET,
        Key=key,
        Body=data,
        ContentType=content_type,
    )


def _safe_put(key: str, data: bytes, content_type: str = "application/octet-stream") -> None:
    """Best-effort R2 PUT: log and swallow errors so callers don't break.

    Cache writes are advisory  -  a transient R2 hiccup must never abort the
    pipeline that produced fresh data the user is waiting for.
    """
    try:
        _r2_put(key, data, content_type=content_type)
    except ClientError as exc:
        logger.warning("R2 PUT failed for %s: %s", key, exc)


def safe_mpn(raw_result: dict[str, Any], lcsc_id: str) -> str:
    """Pick the safe-filename MPN for an R2 key, falling back to the LCSC ID.

    Imported lazily to keep ``cache`` decoupled from ``parser`` at import
    time (parser pulls in pydantic models and is heavier to load).
    """
    from easyeda_parser.parser import extract_mpn
    from easyeda_parser.utils import safe_filename

    mpn = extract_mpn(raw_result) or lcsc_id
    safe = safe_filename(mpn)
    return safe if safe != "unnamed" else safe_filename(lcsc_id)


def _read_lcsc_pointer(lcsc_id: str) -> str | None:
    """Look up the MPN folder name for a given LCSC ID via the index file.

    The index entry is ``lcsc/<LCSC>.json`` with body ``{"mpn": "<safe_mpn>"}``.
    Returns the (already safe-filename'd) MPN string the index points at,
    or ``None`` when no index entry exists or the body is unparseable.
    """
    raw = _r2_get(f"lcsc/{lcsc_id}.json")
    if raw is None:
        return None
    try:
        data = json.loads(raw)
    except (ValueError, TypeError):
        logger.warning("Malformed lcsc/%s.json  -  treating as cache miss", lcsc_id)
        return None
    if not isinstance(data, dict):
        return None
    mpn = data.get("mpn")
    if not isinstance(mpn, str) or not mpn:
        return None
    return mpn


def fetch_component(
    lcsc_id: str,
    fetch_fn: Callable[[], dict[str, Any]],
    no_cache: bool = False,
) -> dict[str, Any]:
    """Fetch the EasyEDA component dict, using R2 as cache when enabled.

    Storage layout (MPN-primary with LCSC index):

    * ``parts/<safe_mpn>/easyeda.json``  -  raw component JSON, the actual data.
    * ``lcsc/<lcsc_id>.json``  -  pointer file with body ``{"mpn": "<safe_mpn>"}``,
      so an LCSC-keyed lookup costs one extra GET to resolve.

    On cache miss we PUT both keys; on a stale index (pointer present but
    data missing) we re-fetch and re-PUT  -  self-healing without manual
    cleanup. Cache writes are best-effort; transient R2 errors log a
    warning and the function still returns fresh data.

    Args:
        lcsc_id: LCSC part number (e.g. ``"C2040"``).
        fetch_fn: Zero-arg callable returning the EasyEDA ``result`` dict.
            Called on cache miss.
        no_cache: If True, skip the cache read but still write the result
            so future calls can hit the cache.

    Returns:
        The component result dict (cached or fresh).
    """
    if not no_cache:
        pointer = _read_lcsc_pointer(lcsc_id)
        if pointer is not None:
            data_key = f"parts/{pointer}/easyeda.json"
            cached = _r2_get(data_key)
            if cached is not None:
                logger.info("[cache] HIT  component %s -> %s", lcsc_id, data_key)
                return json.loads(cached)  # type: ignore[no-any-return]
            logger.info(
                "[cache] STALE component %s -> %s missing, re-fetching",
                lcsc_id,
                data_key,
            )
        else:
            logger.info("[cache] MISS component %s", lcsc_id)

    result = fetch_fn()
    folder = safe_mpn(result, lcsc_id)
    data_key = f"parts/{folder}/easyeda.json"
    # Pretty-print and preserve raw UTF-8 (Ω, ±, etc.)  -  matches what
    # EasyEDA actually returns and reads naturally in any UTF-8-aware
    # tool (`jq`, `cat`, every JSON parser).
    _safe_put(
        data_key,
        json.dumps(result, indent=2, ensure_ascii=False).encode("utf-8"),
        content_type="application/json",
    )
    _safe_put(
        f"lcsc/{lcsc_id}.json",
        json.dumps({"mpn": folder}, indent=2).encode("utf-8") + b"\n",
        content_type="application/json",
    )
    return result


def fetch_step(
    lcsc_id: str,
    safe_mpn: str,
    fetch_fn: Callable[[], bytes | None],
    no_cache: bool = False,
) -> bytes | None:
    """Fetch a STEP file's bytes, using R2 as cache when enabled.

    Stored at ``parts/<safe_mpn>/model.step``. Callers must pass the
    already-sanitized MPN  -  this is normally just ``safe_filename(component.mpn
    or lcsc_id)``, where ``component`` is the result of an immediately
    preceding ``fetch_component`` + ``parse_component`` call.

    The ``lcsc_id`` is kept in the signature so logs can correlate STEP
    fetches with the LCSC ID the user typed; it is not used as a key.

    Args:
        lcsc_id: LCSC part number, for logging only.
        safe_mpn: Already-sanitized MPN, used as the parts/ folder name.
            Must match what ``fetch_component`` would have written for
            the same part.
        fetch_fn: Zero-arg callable returning the STEP bytes or ``None``
            on download failure. Called on cache miss.
        no_cache: If True, skip the cache read but still write on success.

    Returns:
        STEP bytes, or ``None`` when the part has no model and the
        downloader returned ``None``.
    """
    key = f"parts/{safe_mpn}/model.step"
    if not no_cache:
        cached = _r2_get(key)
        if cached is not None:
            logger.info("[cache] HIT  step %s -> %s", lcsc_id, key)
            return cached
        logger.info("[cache] MISS step %s", lcsc_id)
    result = fetch_fn()
    if result is not None:
        _safe_put(key, result, content_type="application/step")
    return result


def fetch_svgs(
    lcsc_id: str,
    safe_mpn: str,
    fetch_fn: Callable[[], dict[str, str | None]],
    no_cache: bool = False,
) -> dict[str, str | None]:
    """Fetch the EasyEDA preview SVGs, using R2 as cache when enabled.

    Stored at ``parts/<safe_mpn>/svgs.json`` as a ``{"symbol_svg": ...,
    "footprint_svg": ...}`` dict. Callers pass the same ``safe_mpn`` that
    ``fetch_component`` would have written, so the preview lands in the
    part's existing folder. ``lcsc_id`` is for log correlation only.

    Args:
        lcsc_id: LCSC part number, for logging only.
        safe_mpn: Already-sanitized MPN (see :func:`safe_mpn`), the parts/
            folder name. Must match what ``fetch_component`` wrote.
        fetch_fn: Zero-arg callable returning the ``{"symbol_svg", "footprint_svg"}``
            dict. Called on cache miss.
        no_cache: If True, skip the cache read but still write on success.

    Returns:
        The ``{"symbol_svg", "footprint_svg"}`` dict (cached or fresh).
    """
    key = f"parts/{safe_mpn}/svgs.json"
    if not no_cache:
        cached = _r2_get(key)
        if cached is not None:
            logger.info("[cache] HIT  svgs %s -> %s", lcsc_id, key)
            return json.loads(cached)  # type: ignore[no-any-return]
        logger.info("[cache] MISS svgs %s", lcsc_id)
    result = fetch_fn()
    _safe_put(
        key,
        json.dumps(result, ensure_ascii=False).encode("utf-8"),
        content_type="application/json",
    )
    return result


# ---------------------------------------------------------------------------
# Local file cache (legacy  -  used for pcbparts_* keys)
# ---------------------------------------------------------------------------


class FileCache:
    """Simple file-based cache with time-to-live expiry.

    Each cache entry is stored as a JSON file containing the payload
    and a ``_cached_at`` timestamp.  Entries older than ``ttl_seconds``
    are treated as stale and re-fetched.

    Args:
        cache_dir: Directory for cache files. Created on first write.
        ttl_seconds: Maximum age in seconds before an entry is stale.
    """

    def __init__(
        self,
        cache_dir: Path = _DEFAULT_CACHE_DIR,
        ttl_seconds: int = _DEFAULT_TTL_SECONDS,
    ) -> None:
        self._cache_dir = cache_dir
        self._ttl_seconds = ttl_seconds

    @property
    def cache_dir(self) -> Path:
        """Return the cache directory path."""
        return self._cache_dir

    def get(self, key: str) -> dict[str, Any] | None:
        """Return cached data for *key* if it exists and is fresh, else ``None``."""
        path = self._key_path(key)
        if not path.exists():
            logger.debug("Cache miss (not found): %s", key)
            return None

        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            logger.warning("Cache read error for %s: %s", key, exc)
            return None

        cached_at = raw.get("_cached_at", 0.0)
        age = time.time() - cached_at
        if age > self._ttl_seconds:
            logger.debug("Cache miss (expired, age=%.0fs): %s", age, key)
            return None

        logger.debug("Cache hit (age=%.0fs): %s", age, key)
        return raw.get("data")  # type: ignore[no-any-return]

    def put(self, key: str, data: dict[str, Any]) -> None:
        """Write *data* to the cache under *key*."""
        self._cache_dir.mkdir(parents=True, exist_ok=True)
        path = self._key_path(key)
        envelope = {
            "_cached_at": time.time(),
            "data": data,
        }
        try:
            path.write_text(json.dumps(envelope, separators=(",", ":")), encoding="utf-8")
            logger.debug("Cached: %s", key)
        except OSError as exc:
            logger.warning("Cache write error for %s: %s", key, exc)

    def get_or_fetch(self, key: str, fetch_fn: Callable[[], dict[str, Any]]) -> dict[str, Any]:
        """Return cached data if fresh, otherwise call *fetch_fn* and cache the result.

        Args:
            key: Cache key.
            fetch_fn: Zero-argument callable that returns the data dict.

        Returns:
            The (possibly cached) data dict.
        """
        cached = self.get(key)
        if cached is not None:
            return cached

        data = fetch_fn()
        self.put(key, data)
        return data

    def clear(self) -> None:
        """Delete all cached files."""
        if not self._cache_dir.exists():
            return

        count = 0
        for path in self._cache_dir.iterdir():
            if path.is_file() and path.suffix == ".json":
                path.unlink()
                count += 1

        logger.info("Cleared %d cache entries from %s", count, self._cache_dir)

    def _key_path(self, key: str) -> Path:
        """Derive a filesystem path from a cache key.

        Keys are sanitised to prevent directory traversal  -  only
        alphanumeric characters and underscores are kept.
        """
        safe_key = "".join(c if c.isalnum() or c == "_" else "_" for c in key)
        return self._cache_dir / f"{safe_key}.json"
