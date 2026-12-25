# CAD Converter

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Release](https://img.shields.io/badge/release-v0.2.0-orange)](https://github.com/mardiansyahgunting1314/CAD-converter/releases/latest)

Small Python utilities to convert **AutoCAD DWG/DXF** into **Esri Shapefile** or **GeoJSON** using **GDAL** (via `osgeo.ogr`) and **GeoPandas**.

## Features

- `converter.py` — reads DWG or DXF with OGR and writes one Shapefile per CAD layer.
- `main.py` — reads CAD through GeoPandas, optionally assigns a CRS when the drawing has none, reprojects to WGS 84 (EPSG:4326), and writes GeoJSON.
- `base.py` — the shared `CadConverter` base class and `ConversionError`.
- `requirements.txt` — minimum Python dependencies.
- `.github/release.yml` — GitHub Release note categories.

## Requirements

- Python 3.9+ (newer versions work when compatible GDAL wheels are available).
- A working **GDAL** stack:
  - the `GDAL` PyPI package provides `osgeo.ogr`;
  - GeoPandas uses GDAL/Fiona under the hood.

On some systems, install the GDAL C library first, then install the Python packages. If `pip install GDAL` fails, use your OS package manager or a **conda** environment with `gdal` and `geopandas` from the **conda-forge** channel.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Shapefile (one file per layer)

```bash
python converter.py drawing.dxf output_folder
```

Without arguments it reads `input.dwg` and writes to `./input`.

### GeoJSON (single file, WGS 84)

```bash
python main.py drawing.dxf output.geojson --assumed-crs 32750
```

Without arguments it reads `input.dwg` and writes `output.geojson`. `--assumed-crs` is the EPSG code of the drawing coordinates and is used only when the file has no CRS. There is no default: without it, a drawing with no CRS is rejected.

Both commands exit with status 1 when the conversion fails.

## Tests

```bash
python -m unittest discover -s tests
```

The tests mock GDAL and GeoPandas.

DWG support depends on the GDAL build. If DWG is unavailable, export the drawing to **DXF** and use that as input.

## Releases

Release notes are published on the [GitHub Releases page](https://github.com/mardiansyahgunting1314/CAD-converter/releases).

- The current release is **v0.2.0**.
- Version history is recorded in [CHANGELOG.md](CHANGELOG.md).
- Release note categories are configured in [`.github/release.yml`](.github/release.yml).
- The release procedure is documented in [RELEASE.md](RELEASE.md).
- A reusable note template is available in [`.github/RELEASE_TEMPLATE.md`](.github/RELEASE_TEMPLATE.md).

## Contributor / Author

This repository is authored and maintained by [Mardiansyah Gunting](https://github.com/mardiansyahgunting1314) (mardiansyah.gunting@gmail.com) only. Release notes and project documentation credit this maintainer as the sole contributor. See [CONTRIBUTORS.md](CONTRIBUTORS.md) for contributor details.

## Project layout

- `converter.py`: DWG/DXF → Shapefile (OGR).
- `main.py`: DWG/DXF → GeoJSON (GeoPandas).
- `base.py`: shared converter base class.
- `tests/`: unit tests.
- `requirements.txt`: Python dependencies.
- `CHANGELOG.md`: version history.
- `RELEASE.md`: GitHub Release procedure.
- `.github/`: GitHub Release configuration and note template.
- `TODO.md`: setup checklist.
- `.gitignore`: ignores caches, environments, IDE files, CAD binaries, and generated GIS outputs.

## Notes

- Large `.dwg`/`.dxf` files and typical GIS outputs are ignored by Git. Keep samples local or use Git LFS if binaries must be tracked.
- IDE metadata is ignored by Git. Remove it from the index if it should not be published.
- Files ignored by Git that were committed earlier remain in Git history until they are removed from the index in a new commit.

## License

Released under the [MIT License](LICENSE).
