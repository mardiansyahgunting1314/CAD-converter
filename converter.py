import os
from osgeo import ogr  # type: ignore[import-not-found]


def convert_cad_to_shp(input_file, output_folder):
    """
    Convert a DWG or DXF file to SHP.
    Make sure the `input_file` extension is correct (`.dwg` or `.dxf`).
    """
    # Checking file extension
    ext = os.path.splitext(input_file)[1].lower()
    if ext == '.dwg':
        driver_name = "DWG"
    elif ext == '.dxf':
        driver_name = "DXF"
    else:
        print("Unsupported format. Please use a `.dwg` or `.dxf` file.")
        return

    # Registering the OGR driver
    ogr.RegisterAll()

    # Getting the source (CAD) and destination (ESRI Shapefile) drivers
    cad_driver = ogr.GetDriverByName(driver_name)
    shp_driver = ogr.GetDriverByName("ESRI Shapefile")

    if cad_driver is None:
        print(f"Error: Driver `{driver_name}` was not found in your GDAL installation.")
        print("Suggestion: Use DXF if your GDAL build does not support DWG.")
        return

    # Opening the source file
    dataset = cad_driver.Open(input_file, 0)  # 0 = read-only
    if dataset is None:
        print(f"Failed to open file: {input_file}")
        return

    # Creating output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created new folder: {output_folder}")

    # CAD files typically contain multiple layers (points, lines, polygons)
    for i in range(dataset.GetLayerCount()):
        layer = dataset.GetLayerByIndex(i)
        layer_name = layer.GetName()

        # Output path for each layer
        output_shp = os.path.join(output_folder, f"{layer_name}.shp")

        # If the SHP already exists, delete it first
        if os.path.exists(output_shp):
            shp_driver.DeleteDataSource(output_shp)

        # Creating the output Shapefile dataset
        out_dataset = shp_driver.CreateDataSource(output_shp)
        if out_dataset is None:
            print(f"Failed to create SHP for layer: {layer_name}")
            continue

        # Copying the layer from CAD to SHP
        out_layer = out_dataset.CopyLayer(layer, layer_name)

        if out_layer is None:
            print(f"Failed to copy layer: {layer_name}")
        else:
            print(f"[SUCCESS] Converted layer: {layer_name} -> {output_shp}")

        # Closing output dataset to flush data
        out_dataset.Destroy()

    # Closing the input file
    dataset.Destroy()
    print("\nConversion completed!")


# ==========================================
# USAGE
# ==========================================
if __name__ == "__main__":
    # Set path to your DWG or DXF file
    file_input = "input.dwg"

    # Extract the filename without its extension
    # Example: "san_marino.dwg" -> "san_marino"
    base_name = os.path.splitext(os.path.basename(file_input))[0]

    # Use that name as the output folder name
    folder_output = f"./{base_name}"

    print(f"Starting conversion of '{file_input}' into '{folder_output}'...\n")

    convert_cad_to_shp(file_input, folder_output)