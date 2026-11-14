"""Tests for easyeda_parser.cache  -  file-based cache with TTL."""

from __future__ import annotations

import json
import time
from pathlib import Path
from unittest.mock import patch

from easyeda_parser import cache
from easyeda_parser.cache import FileCache

# ---------------------------------------------------------------------------
# Basic put/get
# ---------------------------------------------------------------------------


class TestPutGet:
    def test_put_and_get_roundtrip(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        data = {"name": "resistor", "value": "1k"}
        cache.put("C21190", data)
        result = cache.get("C21190")
        assert result == data

    def test_get_nonexistent_key_returns_none(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        assert cache.get("C99999") is None

    def test_put_creates_cache_dir(self, tmp_path: Path) -> None:
        cache_dir = tmp_path / "nested" / "cache"
        cache = FileCache(cache_dir=cache_dir, ttl_seconds=3600)
        cache.put("key", {"test": True})
        assert cache_dir.exists()

    def test_multiple_keys(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        cache.put("A", {"id": 1})
        cache.put("B", {"id": 2})
        assert cache.get("A") == {"id": 1}
        assert cache.get("B") == {"id": 2}

    def test_overwrite_existing_key(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        cache.put("key", {"v": 1})
        cache.put("key", {"v": 2})
        assert cache.get("key") == {"v": 2}


# ---------------------------------------------------------------------------
# TTL expiration
# ---------------------------------------------------------------------------


class TestTTL:
    def test_fresh_entry_returned(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        cache.put("key", {"fresh": True})
        assert cache.get("key") == {"fresh": True}

    def test_expired_entry_returns_none(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=1)
        cache.put("key", {"data": True})

        # Mock time.time() to simulate TTL expiration
        with patch("easyeda_parser.cache.time.time", return_value=time.time() + 10):
            result = cache.get("key")
        assert result is None

    def test_zero_ttl_always_expired(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=0)
        cache.put("key", {"data": True})
        # Even immediately, a 0-second TTL means any age > 0 is expired
        # time.time() has progressed slightly, so age > 0
        with patch("easyeda_parser.cache.time.time", return_value=time.time() + 0.1):
            assert cache.get("key") is None


# ---------------------------------------------------------------------------
# get_or_fetch
# ---------------------------------------------------------------------------


class TestGetOrFetch:
    def test_cache_miss_calls_fetch(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        fetch_called = False

        def fetch_fn() -> dict:
            nonlocal fetch_called
            fetch_called = True
            return {"fetched": True}

        result = cache.get_or_fetch("key", fetch_fn)
        assert fetch_called
        assert result == {"fetched": True}

    def test_cache_hit_skips_fetch(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        cache.put("key", {"cached": True})

        def fetch_fn() -> dict:
            raise AssertionError("fetch_fn should not be called on cache hit")

        result = cache.get_or_fetch("key", fetch_fn)
        assert result == {"cached": True}

    def test_get_or_fetch_caches_result(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        call_count = 0

        def fetch_fn() -> dict:
            nonlocal call_count
            call_count += 1
            return {"count": call_count}

        # First call fetches
        r1 = cache.get_or_fetch("key", fetch_fn)
        assert r1 == {"count": 1}
        assert call_count == 1

        # Second call uses cache
        r2 = cache.get_or_fetch("key", fetch_fn)
        assert r2 == {"count": 1}
        assert call_count == 1  # Not called again

    def test_get_or_fetch_after_expiry_refetches(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=1)
        call_count = 0

        def fetch_fn() -> dict:
            nonlocal call_count
            call_count += 1
            return {"count": call_count}

        r1 = cache.get_or_fetch("key", fetch_fn)
        assert r1 == {"count": 1}

        # Simulate expiry
        with patch("easyeda_parser.cache.time.time", return_value=time.time() + 10):
            r2 = cache.get_or_fetch("key", fetch_fn)
        assert r2 == {"count": 2}
        assert call_count == 2


# ---------------------------------------------------------------------------
# Key sanitization
# ---------------------------------------------------------------------------


class TestKeySanitization:
    def test_normal_key(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache")
        cache.put("C21190", {"ok": True})
        assert cache.get("C21190") == {"ok": True}

    def test_key_with_special_chars(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache")
        cache.put("foo/bar/../etc", {"ok": True})
        assert cache.get("foo/bar/../etc") == {"ok": True}
        # Verify no directory traversal
        assert not (tmp_path / "etc").exists()

    def test_key_with_dots_and_slashes(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache")
        cache.put("../../secret", {"ok": True})
        # Should be stored safely inside cache dir
        cached_files = list((tmp_path / "cache").glob("*.json"))
        assert len(cached_files) == 1
        assert cached_files[0].parent == tmp_path / "cache"


# ---------------------------------------------------------------------------
# Clear
# ---------------------------------------------------------------------------


class TestClear:
    def test_clear_removes_entries(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache")
        cache.put("a", {"x": 1})
        cache.put("b", {"x": 2})
        assert cache.get("a") is not None
        cache.clear()
        assert cache.get("a") is None
        assert cache.get("b") is None

    def test_clear_on_nonexistent_dir(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "nonexistent")
        cache.clear()  # Should not raise


# ---------------------------------------------------------------------------
# Corrupt cache files
# ---------------------------------------------------------------------------


class TestCorruptData:
    def test_corrupt_json_returns_none(self, tmp_path: Path) -> None:
        cache = FileCache(cache_dir=tmp_path / "cache")
        # Write corrupt data manually
        (tmp_path / "cache").mkdir(parents=True, exist_ok=True)
        path = tmp_path / "cache" / "key.json"
        path.write_text("not valid json", encoding="utf-8")
        assert cache.get("key") is None

    def test_missing_cached_at_returns_none(self, tmp_path: Path) -> None:
        """If _cached_at is missing (0.0 default), entry is treated as very old."""
        cache = FileCache(cache_dir=tmp_path / "cache", ttl_seconds=3600)
        (tmp_path / "cache").mkdir(parents=True, exist_ok=True)
        path = tmp_path / "cache" / "key.json"
        # Write valid JSON but without _cached_at (defaults to 0.0, very old)
        path.write_text(json.dumps({"data": {"test": True}}), encoding="utf-8")
        # With default _cached_at=0.0, age is huge, so should be expired
        assert cache.get("key") is None


# ---------------------------------------------------------------------------
# Cache dir property
# ---------------------------------------------------------------------------


class TestCacheDir:
    def test_cache_dir_property(self, tmp_path: Path) -> None:
        fc = FileCache(cache_dir=tmp_path / "my_cache")
        assert fc.cache_dir == tmp_path / "my_cache"


# ---------------------------------------------------------------------------
# R2 preview SVG cache (fetch_svgs) + public safe_mpn
# ---------------------------------------------------------------------------


class TestFetchSvgs:
    # These patch the R2 boundary (_r2_get/_safe_put) directly so the tests are
    # hermetic  -  they never read or WRITE real R2, even when the dev shell has
    # live R2 credentials in the environment.

    def test_miss_calls_fetch_and_writes(self) -> None:
        calls = []

        def _fetch() -> dict[str, str | None]:
            calls.append(1)
            return {"symbol_svg": "<svg>s</svg>", "footprint_svg": "<svg>f</svg>"}

        with (
            patch("easyeda_parser.cache._r2_get", return_value=None),
            patch("easyeda_parser.cache._safe_put") as mock_put,
        ):
            result = cache.fetch_svgs("C21190", "TESTPART", _fetch)

        assert result == {"symbol_svg": "<svg>s</svg>", "footprint_svg": "<svg>f</svg>"}
        assert len(calls) == 1
        mock_put.assert_called_once()  # fresh result written back to the part folder

    def test_hit_skips_fetch(self) -> None:
        cached = json.dumps(
            {"symbol_svg": "<svg>cached</svg>", "footprint_svg": None}
        ).encode("utf-8")

        def _fetch() -> dict[str, str | None]:
            raise AssertionError("fetch_fn must not run on a cache hit")

        with (
            patch("easyeda_parser.cache._r2_get", return_value=cached),
            patch("easyeda_parser.cache._safe_put") as mock_put,
        ):
            result = cache.fetch_svgs("C21190", "TESTPART", _fetch)

        assert result == {"symbol_svg": "<svg>cached</svg>", "footprint_svg": None}
        mock_put.assert_not_called()

    def test_no_cache_bypasses_read(self) -> None:
        calls = []

        def _fetch() -> dict[str, str | None]:
            calls.append(1)
            return {"symbol_svg": "a", "footprint_svg": "b"}

        with (
            patch("easyeda_parser.cache._r2_get") as mock_get,
            patch("easyeda_parser.cache._safe_put"),
        ):
            result = cache.fetch_svgs("C21190", "TESTPART", _fetch, no_cache=True)

        mock_get.assert_not_called()
        assert len(calls) == 1
        assert result == {"symbol_svg": "a", "footprint_svg": "b"}


class TestSafeMpnPublic:
    def test_falls_back_to_lcsc_when_no_mpn(self) -> None:
        assert cache.safe_mpn({}, "C21190") == "C21190"
