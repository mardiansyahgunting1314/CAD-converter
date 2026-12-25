"""Convert a DWG or DXF file to one ESRI Shapefile per CAD layer (GDAL/OGR)."""

import argparse
import os
from typing import Any, List, Optional

from base import CadConverter, ConversionError

DEFAULT_INPUT = "input.dwg"


class ShapefileConverter(CadConverter):
    """Writes every CAD layer to its own Shapefile in the output folder."""

    DRIVERS = {".dwg": "DWG", ".dxf": "DXF"}

    def __init__(self, input_path: str, output_path: str, ogr: Any = None) -> None:
        super().__init__(input_path, output_path)
        self._ogr = ogr

    def driver_name(self) -> str:
        """Return the OGR driver name for the input file extension."""
        ext = os.path.splitext(self.input_path)[1].lower()
        if ext not in self.DRIVERS:
            raise ConversionError("Unsupported format. Please use a `.dwg` or `.dxf` file.")
        return self.DRIVERS[ext]

    def convert(self) -> None:
        driver_name = self.driver_name()
        ogr = self._ogr or self._load_ogr()

        # Registering the OGR driver
        ogr.RegisterAll()

        cad_driver = ogr.GetDriverByName(driver_name)
        shp_driver = ogr.GetDriverByName("ESRI Shapefile")

        if cad_driver is None:
            raise ConversionError(
                f"Error: Driver `{driver_name}` was not found in your GDAL installation.\n"
                "Suggestion: Use DXF if your GDAL build does not support DWG."
            )

        dataset = cad_driver.Open(self.input_path, 0)  # 0 = read-only
        if dataset is None:
            raise ConversionError(f"Failed to open file: {self.input_path}")

        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)
            print(f"Created new folder: {self.output_path}")

        # CAD files typically contain multiple layers (points, lines, polygons)
        for i in range(dataset.GetLayerCount()):
            self._export_layer(shp_driver, dataset.GetLayerByIndex(i))

        dataset.Destroy()
        print("\nConversion completed!")

    def _export_layer(self, shp_driver: Any, layer: Any) -> None:
        layer_name = layer.GetName()
        output_shp = os.path.join(self.output_path, f"{layer_name}.shp")

        # If the SHP already exists, delete it first
        if os.path.exists(output_shp):
            shp_driver.DeleteDataSource(output_shp)

        out_dataset = shp_driver.CreateDataSource(output_shp)
        if out_dataset is None:
            print(f"Failed to create SHP for layer: {layer_name}")
            return

        # Copying the layer from CAD to SHP
        if out_dataset.CopyLayer(layer, layer_name) is None:
            print(f"Failed to copy layer: {layer_name}")
        else:
            print(f"[SUCCESS] Converted layer: {layer_name} -> {output_shp}")

        # Closing output dataset to flush data
        out_dataset.Destroy()

    @staticmethod
    def _load_ogr() -> Any:
        try:
            from osgeo import ogr  # type: ignore[import-not-found]
        except ImportError as e:
            raise ConversionError(
                "Error: GDAL Python bindings (`osgeo`) are not installed. See requirements.txt."
            ) from e
        return ogr


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert DWG/DXF to Shapefiles, one per layer.")
    parser.add_argument("input", nargs="?", default=DEFAULT_INPUT,
                        help=f"DWG or DXF file (default: {DEFAULT_INPUT})")
    parser.add_argument("output", nargs="?",
                        help="output folder (default: ./<input file name>)")
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    # Default output folder is the file name without its extension
    output = args.output or f"./{os.path.splitext(os.path.basename(args.input))[0]}"

    print(f"Starting conversion of '{args.input}' into '{output}'...\n")
    try:
        ShapefileConverter(args.input, output).convert()
    except ConversionError as e:
        print(e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
