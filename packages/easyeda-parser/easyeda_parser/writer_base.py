"""Abstract writer interface shared by EDA-format writers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from easyeda_parser.models import ComponentData


class Writer(ABC):
    """Base class for all output format writers."""

    @abstractmethod
    def write(
        self,
        components: list[ComponentData],
        output_dir: Path,
        output_name: str,
    ) -> list[Path]:
        """Write component data to one or more library files.

        Args:
            components: Parsed component data from the intermediate JSON.
            output_dir: Directory to write output files into.
            output_name: Base name for output files (no extension).

        Returns:
            List of paths to the files that were created.
        """

    @property
    @abstractmethod
    def format_name(self) -> str:
        """Human-readable name of this output format."""
