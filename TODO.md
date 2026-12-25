# Repository checklist

Use this list when setting up or polishing this project.

## Release

- [x] Document version history in `CHANGELOG.md`.
- [x] Document the GitHub Release procedure in `RELEASE.md`.
- [x] Configure GitHub Release note categories in `.github/release.yml`.
- [x] Add a reusable release note template in `.github/RELEASE_TEMPLATE.md`.
- [x] Credit only Mardiansyah Gunting as author/contributor in release documentation and the README.
- [ ] Publish `v0.1.0` on the GitHub Releases page after these changes are pushed.

## Files to customize

- No source edits are needed: pass paths and `--assumed-crs` on the command line (see the README).

## Git and large files

- [ ] Keep `.dwg`/`.dxf` files local as needed; they are listed in `.gitignore` so they are not committed by default.
- [ ] If large CAD files were committed before `.gitignore` existed, remove them from the index while keeping the local files:
  `git rm --cached -- <file>`
  Then commit. Use Git Large File Storage (Git LFS) only if binaries must be tracked on the remote.
- [ ] Remove tracked IDE metadata from the index if it should not be published: `git rm -r --cached .idea`.

## Environment

- [ ] Create a virtual environment and install dependencies from `requirements.txt`.
- [ ] If GDAL fails to install via pip, install GDAL on your system first, or use a conda environment with `gdal` and `geopandas` from conda-forge.
