# CAD Converter

Small Python utilities to convert **AutoCAD DWG/DXF** into **Esri Shapefile** or **GeoJSON**, using **GDAL** (via `osgeo.ogr`) and **GeoPandas**.

## Features

- **`converter.py`** — Reads DWG or DXF with OGR and writes one Shapefile per CAD layer.
- **`main.py`** — Reads CAD through GeoPandas, optionally assigns a CRS when the drawing has none, reprojects to WGS 84 (EPSG:4326), and writes GeoJSON.

## Requirements

- Python 3.10+ recommended (3.13 works if wheels exist for your platform).
- A working **GDAL** stack: the `GDAL` PyPI package supplies `osgeo.ogr`; GeoPandas uses GDAL/Fiona under the hood.

On some systems, install GDAL (the C library) first, then install Python packages. If `pip install GDAL` fails, use your OS package manager or a **conda** environment with `gdal` and `geopandas` from the **conda-forge** channel.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

**Shapefile (per layer)** — edit the paths in `converter.py` under `if __name__ == "__main__"`, then:

```bash
python converter.py
```

**GeoJSON (single file, WGS 84)** — set input path, output path, and EPSG in `main.py` under `if __name__ == "__main__"`, then:

```bash
python main.py
```

DWG support depends on your GDAL build; if DWG is unavailable, export from CAD to **DXF** and use that as input.

## Project layout

- `converter.py`: DWG/DXF → Shapefile (OGR)
- `main.py`: DWG/DXF → GeoJSON (GeoPandas)
- `requirements.txt`: Python dependencies
- `TODO.md`: Checklist and files to customize

## Notes

- Large `.dwg` / `.dxf` and typical GIS outputs are ignored by Git via `.gitignore`; keep samples local or use Git LFS if you must track binaries.
- See **`TODO.md`** for a concrete checklist (paths to change, GDAL install tips, optional license/CI).

## License

Specify a license in a `LICENSE` file when you publish this repository.
