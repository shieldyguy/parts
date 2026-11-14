"""Exception hierarchy for easyeda-parser.

The base class is intentionally vendor-neutral: this package is shared by
multiple EDA-format apps (Altium, DipTrace, etc.), and its exceptions
should not embed any one app's name.
"""


class EasyEdaError(Exception):
    """Base exception for all easyeda-parser errors."""


class ApiError(EasyEdaError):
    """HTTP or network failure when communicating with the EasyEDA API."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        self.status_code = status_code
        super().__init__(message)


class ParseError(EasyEdaError):
    """Failure parsing EasyEDA shape strings or other data formats."""


class ValidationError(EasyEdaError):
    """Data validation failure (e.g., missing required fields, out-of-range values)."""
