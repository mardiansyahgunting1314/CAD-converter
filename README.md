# CAD Converter

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Release](https://img.shields.io/badge/release-v0.1.0-orange)](https://github.com/mardiansyahgunting1314/CAD-converter/releases/latest)

Small Python utilities to convert **AutoCAD DWG/DXF** into **Esri Shapefile** or **GeoJSON** using **GDAL** (via `osgeo.ogr`) and **GeoPandas**.

## Features

- `converter.py` — reads DWG or DXF with OGR and writes one Shapefile per CAD layer.
- `main.py` — reads CAD through GeoPandas, optionally assigns a CRS when the drawing has none, reprojects to WGS 84 (EPSG:4326), and writes GeoJSON.
- `requirements.txt` — minimum Python dependencies.
- `.github/release.yml` — GitHub Release note categories.

## Requirements

- Python 3.10+ recommended (Python 3.13 works when compatible wheels are available).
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

Edit the paths in the `if __name__ == "__main__"` block of `converter.py`, then run:

```bash
python converter.py
```

### GeoJSON (single file, WGS 84)

Set the input path, output path, and EPSG code in the `if __name__ == "__main__"` block of `main.py`, then run:

```bash
python main.py
```

DWG support depends on the GDAL build. If DWG is unavailable, export the drawing to **DXF** and use that as input.

## Releases

Release notes are published on the [GitHub Releases page](https://github.com/mardiansyahgunting1314/CAD-converter/releases).

- The current release is **v0.1.0**.
- Version history is recorded in [CHANGELOG.md](CHANGELOG.md).
- Release note categories are configured in [`.github/release.yml`](.github/release.yml).
- The release procedure is documented in [RELEASE.md](RELEASE.md).
- A reusable note template is available in [`.github/RELEASE_TEMPLATE.md`](.github/RELEASE_TEMPLATE.md).

## Contributor / Author

This repository is authored and maintained by [Mardiansyah Gunting](https://github.com/mardiansyahgunting1314) (mardiansyah.gunting@gmail.com) only. Release notes and project documentation credit this maintainer as the sole contributor. See [CONTRIBUTORS.md](CONTRIBUTORS.md) for contributor details.

## Project layout

- `converter.py`: DWG/DXF → Shapefile (OGR).
- `main.py`: DWG/DXF → GeoJSON (GeoPandas).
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
