import geopandas as gpd
import warnings


def convert_cad_to_geojson(input_file, output_file, assumed_crs=None):
    print(f"Reading CAD file: {input_file}...")

    try:
        # Read using GeoPandas (DXF is supported out of the box, and DWG if your GDAL driver supports it)
        # The 'layer' parameter can be adjusted if you want to extract a specific layer
        # (e.g. layer='entities').
        gdf = gpd.read_file(input_file)

        # 1. Detecting the global spatial reference (CRS)
        current_crs = gdf.crs

        if current_crs:
            print(f"[SUCCESS] Detected embedded CRS: {current_crs.name} ({current_crs.srs})")
        else:
            print("[WARNING] No spatial reference (CRS) detected in the DWG/DXF file.")
            print("CAD files are often drawn without coordinate system metadata.")

            if assumed_crs:
                print(f"[INFO] Applying the assumed/provided CRS: EPSG:{assumed_crs}")
                # Set the initial CRS (this does not reproject; it tells GeoPandas what coordinates mean)
                gdf.set_crs(epsg=assumed_crs, inplace=True, allow_override=True)
            else:
                raise ValueError(
                    "Failed to process: you must provide 'assumed_crs' "
                    "(e.g. 32750 for UTM zone 50S) because the CAD file has no CRS metadata."
                )

        # 2. Reprojecting to WGS 84 (EPSG:4326)
        print("Reprojecting geometry coordinates to WGS 84 (EPSG:4326)...")
        gdf_wgs84 = gdf.to_crs(epsg=4326)

        # GeoPandas sometimes reads CAD with a Z dimension (3D). GeoJSON in WGS84 is typically 2D.
        # If you encounter geometry errors during export, you can use this line to force 2D:
        # force_2d_wkb = lambda geom: wkb.loads(wkb.dumps(geom, output_dimension=2))

        # 3. Saving to GeoJSON
        gdf_wgs84.to_file(output_file, driver="GeoJSON")
        print(f"[SUCCESS] Conversion completed and saved to: {output_file}")

    except Exception as e:
        print(f"[ERROR] An error occurred: {e}")


# ==========================================
# USAGE
# ==========================================
if __name__ == "__main__":
    # Set paths to your DWG or DXF (DXF if your GDAL build has no DWG driver).
    file_input = "input.dwg"
    file_output = "output.geojson"

    # If the CAD file has no CRS metadata, set the EPSG code for the coordinates
    # (e.g. UTM zone for your region). Use None if CRS is already embedded.
    epsg_awal = 32750

    convert_cad_to_geojson(file_input, file_output, assumed_crs=epsg_awal)