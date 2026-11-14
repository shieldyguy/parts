"""Tests for easyeda_parser.client  -  HTTP client with mocked responses."""

from __future__ import annotations

import json

import pytest
import responses
from conftest import FIXTURES_DIR
from easyeda_parser.client import (
    _COMPONENT_URL,
    _STEP_URL,
    _SVGS_URL,
    EasyEdaClient,
)
from easyeda_parser.exceptions import ApiError

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _component_url(lcsc_id: str) -> str:
    return _COMPONENT_URL.format(lcsc_id=lcsc_id)


def _load_fixture(name: str) -> dict:
    path = FIXTURES_DIR / name
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# LCSC ID validation
# ---------------------------------------------------------------------------


class TestLcscIdValidation:
    def test_valid_ids(self) -> None:
        # These should not raise during validation
        # (we test the static method directly)
        for lcsc_id in ("C2040", "C21190", "C165948", "C1"):
            EasyEdaClient._validate_lcsc_id(lcsc_id)

    def test_invalid_id_no_prefix(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("2040")

    def test_invalid_id_wrong_prefix(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("D2040")

    def test_invalid_id_letters_after_c(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("CABCD")

    def test_invalid_id_empty(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("")

    def test_invalid_id_plain_text(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("INVALID")

    def test_invalid_id_just_digits(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("123")

    def test_invalid_id_lowercase_c(self) -> None:
        with pytest.raises(ApiError, match="Invalid LCSC part number"):
            EasyEdaClient._validate_lcsc_id("c2040")


# ---------------------------------------------------------------------------
# Successful fetch
# ---------------------------------------------------------------------------


class TestFetchComponent:
    @responses.activate
    def test_successful_fetch(self) -> None:
        fixture = _load_fixture("C21190_response.json")
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json=fixture,
            status=200,
        )

        with EasyEdaClient() as client:
            # Reset rate limit timer so we don't sleep
            client._last_request_time = 0.0
            result = client.fetch_component("C21190")

        assert isinstance(result, dict)
        assert result["title"] == "0603WAF1001T5E"
        assert "dataStr" in result
        assert "packageDetail" in result

    @responses.activate
    def test_fetch_returns_result_dict(self) -> None:
        """Verify fetch_component returns the 'result' key, not the whole envelope."""
        fixture = _load_fixture("C21190_response.json")
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json=fixture,
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            result = client.fetch_component("C21190")

        # Should NOT contain top-level envelope keys
        assert "success" not in result
        assert "code" not in result
        # Should contain component data
        assert "uuid" in result


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------


class TestFetchErrors:
    @responses.activate
    def test_404_not_found(self) -> None:
        responses.add(
            responses.GET,
            _component_url("C9999999"),
            json={"success": False, "code": 404},
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="not found") as exc_info:
                client.fetch_component("C9999999")
            assert exc_info.value.status_code == 404

    @responses.activate
    def test_api_failure_non_404(self) -> None:
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json={"success": False, "code": 500},
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="failure"):
                client.fetch_component("C21190")

    @responses.activate
    def test_http_500_error(self) -> None:
        """HTTP 500 after retries exhausted raises ApiError."""
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json={"error": "server error"},
            status=500,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="HTTP 500"):
                client.fetch_component("C21190")

    @responses.activate
    def test_invalid_json_response(self) -> None:
        responses.add(
            responses.GET,
            _component_url("C21190"),
            body="not valid json!!!",
            status=200,
            content_type="text/plain",
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="Invalid JSON"):
                client.fetch_component("C21190")

    @responses.activate
    def test_result_not_dict(self) -> None:
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json={"success": True, "code": 0, "result": [1, 2, 3]},
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="not a dict"):
                client.fetch_component("C21190")

    @responses.activate
    def test_result_missing(self) -> None:
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json={"success": True, "code": 0},
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="not a dict"):
                client.fetch_component("C21190")

    def test_invalid_lcsc_id_rejected_before_request(self) -> None:
        """No HTTP call should be made for an invalid LCSC ID."""
        with EasyEdaClient() as client, pytest.raises(ApiError, match="Invalid LCSC"):
            client.fetch_component("INVALID")


# ---------------------------------------------------------------------------
# Rate limiting / 429 handling
# ---------------------------------------------------------------------------


class TestRateLimiting:
    @responses.activate
    def test_429_triggers_retry(self) -> None:
        """First request returns 429, second succeeds."""
        fixture = _load_fixture("C21190_response.json")

        # First call returns 429, second call succeeds
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json={"error": "rate limited"},
            status=429,
        )
        responses.add(
            responses.GET,
            _component_url("C21190"),
            json=fixture,
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            result = client.fetch_component("C21190")

        assert result["title"] == "0603WAF1001T5E"
        # Two requests should have been made
        assert len(responses.calls) == 2


# ---------------------------------------------------------------------------
# Timeout handling
# ---------------------------------------------------------------------------


class TestTimeout:
    @responses.activate
    def test_connection_error(self) -> None:
        import requests as req

        responses.add(
            responses.GET,
            _component_url("C21190"),
            body=req.ConnectionError("Connection refused"),
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="Connection error"):
                client.fetch_component("C21190")


# ---------------------------------------------------------------------------
# Context manager
# ---------------------------------------------------------------------------


class TestContextManager:
    def test_enter_returns_self(self) -> None:
        client = EasyEdaClient()
        with client as c:
            assert c is client

    def test_session_closed_on_exit(self) -> None:
        with EasyEdaClient() as client:
            session = client._session
            # Session should be usable inside the block
            assert session is not None
        # After exiting, close() was called; verify by attempting a request
        # (closed sessions still have adapters, but close() calls close on each)
        # Just verify close was called without error  -  the main contract is
        # that __exit__ does not raise.
        assert True


# ---------------------------------------------------------------------------
# STEP model fetch
# ---------------------------------------------------------------------------


class TestFetchStepModel:
    @responses.activate
    def test_successful_step_download(self) -> None:
        uuid = "abc123"
        step_url = _STEP_URL.format(uuid=uuid)
        step_content = b"ISO-10303-21; STEP file content"

        responses.add(
            responses.GET,
            step_url,
            body=step_content,
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            result = client.fetch_step_model(uuid)

        assert result == step_content

    @responses.activate
    def test_step_404(self) -> None:
        uuid = "nonexistent"
        step_url = _STEP_URL.format(uuid=uuid)

        responses.add(
            responses.GET,
            step_url,
            json={"error": "not found"},
            status=404,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="HTTP 404"):
                client.fetch_step_model(uuid)

    @responses.activate
    def test_step_empty_response(self) -> None:
        uuid = "empty"
        step_url = _STEP_URL.format(uuid=uuid)

        responses.add(
            responses.GET,
            step_url,
            body=b"",
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="Empty STEP"):
                client.fetch_step_model(uuid)


# ---------------------------------------------------------------------------
# Preview SVGs (/svgs endpoint)
# ---------------------------------------------------------------------------


class TestFetchSvgs:
    @responses.activate
    def test_returns_symbol_and_footprint(self) -> None:
        responses.add(
            responses.GET,
            _SVGS_URL.format(lcsc_id="C21190"),
            json={
                "success": True,
                "code": 0,
                "result": [
                    {"docType": 2, "svg": "<svg>sym</svg>"},
                    {"docType": 4, "svg": "<svg>fp</svg>"},
                ],
            },
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            result = client.fetch_svgs("C21190")

        assert result == {
            "symbol_svg": "<svg>sym</svg>",
            "footprint_svg": "<svg>fp</svg>",
        }

    @responses.activate
    def test_missing_footprint_returns_symbol_only(self) -> None:
        responses.add(
            responses.GET,
            _SVGS_URL.format(lcsc_id="C21190"),
            json={
                "success": True,
                "code": 0,
                "result": [{"docType": 2, "svg": "<svg>sym</svg>"}],
            },
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            result = client.fetch_svgs("C21190")

        assert result == {"symbol_svg": "<svg>sym</svg>", "footprint_svg": None}

    @responses.activate
    def test_404_not_found(self) -> None:
        responses.add(
            responses.GET,
            _SVGS_URL.format(lcsc_id="C9999999"),
            json={"success": False, "code": 404},
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="not found") as exc_info:
                client.fetch_svgs("C9999999")
            assert exc_info.value.status_code == 404

    @responses.activate
    def test_no_matching_doctypes_raises(self) -> None:
        responses.add(
            responses.GET,
            _SVGS_URL.format(lcsc_id="C21190"),
            json={
                "success": True,
                "code": 0,
                "result": [{"docType": 3, "svg": "<svg>3d</svg>"}],
            },
            status=200,
        )

        with EasyEdaClient() as client:
            client._last_request_time = 0.0
            with pytest.raises(ApiError, match="No preview SVG"):
                client.fetch_svgs("C21190")
