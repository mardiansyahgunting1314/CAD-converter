import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base import CadConverter, ConversionError  # noqa: E402
from converter import ShapefileConverter  # noqa: E402
from main import GeoJsonConverter, parse_args  # noqa: E402


@mock.patch("builtins.print")
class GeoJsonConverterTest(unittest.TestCase):
    def make(self, crs, assumed=None):
        gpd = mock.Mock()
        gpd.read_file.return_value.crs = crs
        return GeoJsonConverter("a.dxf", "a.geojson", assumed, gpd=gpd), gpd

    def test_no_crs_and_no_flag_fails(self, _print):
        converter, gpd = self.make(None)
        with self.assertRaisesRegex(ConversionError, "you must provide 'assumed_crs'"):
            converter.convert()
        gpd.read_file.return_value.to_crs.assert_not_called()

    def test_assumed_crs_applied(self, _print):
        converter, gpd = self.make(None, 32750)
        converter.convert()
        gdf = gpd.read_file.return_value
        gdf.set_crs.assert_called_once_with(epsg=32750, inplace=True, allow_override=True)
        gdf.to_crs.return_value.to_file.assert_called_once_with("a.geojson", driver="GeoJSON")

    def test_embedded_crs_kept(self, _print):
        converter, gpd = self.make(mock.Mock(), 32750)
        converter.convert()
        gpd.read_file.return_value.set_crs.assert_not_called()

    def test_no_default_crs(self, _print):
        self.assertIsNone(parse_args([]).assumed_crs)


@mock.patch("builtins.print")
class ShapefileConverterTest(unittest.TestCase):
    def test_base_is_abstract(self, _print):
        with self.assertRaises(TypeError):
            CadConverter("a", "b")

    def test_unsupported_extension(self, _print):
        with self.assertRaisesRegex(ConversionError, "Unsupported format"):
            ShapefileConverter("a.txt", "out", ogr=mock.Mock()).convert()

    def test_missing_driver(self, _print):
        ogr = mock.Mock()
        ogr.GetDriverByName.return_value = None
        with self.assertRaisesRegex(ConversionError, "Driver `DWG` was not found"):
            ShapefileConverter("a.dwg", "out", ogr=ogr).convert()

    def test_one_shapefile_per_layer(self, _print):
        ogr = mock.MagicMock()
        dataset = ogr.GetDriverByName.return_value.Open.return_value
        dataset.GetLayerCount.return_value = 2
        with tempfile.TemporaryDirectory() as folder:
            ShapefileConverter("a.dxf", folder, ogr=ogr).convert()
        create = ogr.GetDriverByName.return_value.CreateDataSource
        self.assertEqual(create.call_count, 2)


if __name__ == "__main__":
    unittest.main()
