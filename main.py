"""Convert a DWG or DXF file to GeoJSON in WGS 84 (GeoPandas)."""

import argparse
from typing import Any, List, Optional

from base import CadConverter, ConversionError

DEFAULT_INPUT = "input.dwg"
DEFAULT_OUTPUT = "output.geojson"


class GeoJsonConverter(CadConverter):
    """Writes the whole drawing to a single GeoJSON file reprojected to EPSG:4326."""

    TARGET_EPSG = 4326

    def __init__(
        self,
        input_path: str,
        output_path: str,
        assumed_crs: Optional[int] = None,
        gpd: Any = None,
    ) -> None:
        super().__init__(input_path, output_path)
        self.assumed_crs = assumed_crs
        self._gpd = gpd

    def convert(self) -> None:
        gpd = self._gpd
        if gpd is None:
            import geopandas as gpd

        print(f"Reading CAD file: {self.input_path}...")
        # DXF is supported out of the box, DWG only if your GDAL driver supports it
        gdf = gpd.read_file(self.input_path)
        self._ensure_crs(gdf)

        print("Reprojecting geometry coordinates to WGS 84 (EPSG:4326)...")
        gdf_wgs84 = gdf.to_crs(epsg=self.TARGET_EPSG)

        gdf_wgs84.to_file(self.output_path, driver="GeoJSON")
        print(f"[SUCCESS] Conversion completed and saved to: {self.output_path}")

    def _ensure_crs(self, gdf: Any) -> None:
        """Keep the embedded CRS, or apply the assumed one when there is none."""
        current_crs = gdf.crs
        if current_crs:
            print(f"[SUCCESS] Detected embedded CRS: {current_crs.name} ({current_crs.srs})")
            return

        print("[WARNING] No spatial reference (CRS) detected in the DWG/DXF file.")
        print("CAD files are often drawn without coordinate system metadata.")
        if not self.assumed_crs:
            raise ConversionError(
                "Failed to process: you must provide 'assumed_crs' with --assumed-crs "
                "(e.g. 32750 for UTM zone 50S) because the CAD file has no CRS metadata."
            )
        print(f"[INFO] Applying the assumed/provided CRS: EPSG:{self.assumed_crs}")
        # This does not reproject; it tells GeoPandas what the coordinates mean
        gdf.set_crs(epsg=self.assumed_crs, inplace=True, allow_override=True)


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert DWG/DXF to GeoJSON (WGS 84).")
    parser.add_argument("input", nargs="?", default=DEFAULT_INPUT,
                        help=f"DWG or DXF file (default: {DEFAULT_INPUT})")
    parser.add_argument("output", nargs="?", default=DEFAULT_OUTPUT,
                        help=f"GeoJSON file to write (default: {DEFAULT_OUTPUT})")
    parser.add_argument("--assumed-crs", type=int, metavar="EPSG",
                        help="EPSG code to apply when the drawing has no CRS (e.g. 32750)")
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    try:
        GeoJsonConverter(args.input, args.output, args.assumed_crs).convert()
    except Exception as e:  # GDAL and pyproj raise many types; report them all
        print(f"[ERROR] An error occurred: {e}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
