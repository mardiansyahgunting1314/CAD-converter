"""Shared base class for the CAD converters."""

from abc import ABC, abstractmethod


class ConversionError(Exception):
    """A conversion could not be completed."""


class CadConverter(ABC):
    """Converts one DWG/DXF file into a GIS format."""

    def __init__(self, input_path: str, output_path: str) -> None:
        self.input_path = input_path
        self.output_path = output_path

    @abstractmethod
    def convert(self) -> None:
        """Run the conversion; raise ConversionError on a known failure."""
