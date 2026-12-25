# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-25

### Added
- Command-line arguments for input and output paths, and `--assumed-crs` for GeoJSON conversion.
- `base.py` with the shared `CadConverter` base class and `ConversionError`.
- Unit tests in `tests/`.

### Changed
- Converters are now classes: `ShapefileConverter` and `GeoJsonConverter`.
- No CRS is assumed by default. A drawing without CRS metadata needs `--assumed-crs`.
- Failed conversions exit with status 1.

## [0.1.0] - 2026-12-20

### Added
- `converter.py`: convert DWG/DXF files to one ESRI Shapefile per CAD layer using GDAL/OGR.
- `main.py`: convert DWG/DXF files to a single GeoJSON in WGS 84 (EPSG:4326) using GeoPandas.
- `requirements.txt`: pinned minimum dependency versions for GeoPandas and GDAL.
- `README.md`: setup, usage, and DWG support notes.
- `TODO.md`: initial setup checklist.
- `.gitignore`: ignore caches, virtual environments, IDE files, CAD binaries, and generated GIS outputs.

### Changed
- Repository documentation and release notes were organized for GitHub Releases.
- IDE metadata is ignored by Git; large CAD binaries must be kept local or tracked with Git LFS.

### Notes
- DWG driver availability depends on the local GDAL build. Use DXF when DWG support is unavailable.

[Unreleased]: https://github.com/mardiansyahgunting1314/CAD-converter/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/mardiansyahgunting1314/CAD-converter/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/mardiansyahgunting1314/CAD-converter/releases/tag/v0.1.0
