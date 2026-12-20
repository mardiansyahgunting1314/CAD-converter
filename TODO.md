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

- `converter.py`: set `file_input` and the output folder in the `if __name__ == "__main__"` block; adjust layer naming if custom output names are needed.
- `main.py`: set `file_input`, `file_output`, and `epsg_awal` in the `if __name__ == "__main__"` block to match your CAD file and coordinate system.

## Git and large files

- [ ] Keep `.dwg`/`.dxf` files local as needed; they are listed in `.gitignore` so they are not committed by default.
- [ ] If large CAD files were committed before `.gitignore` existed, remove them from the index while keeping the local files:
  `git rm --cached -- <file>`
  Then commit. Use Git Large File Storage (Git LFS) only if binaries must be tracked on the remote.
- [ ] Remove tracked IDE metadata from the index if it should not be published: `git rm -r --cached .idea`.

## Environment

- [ ] Create a virtual environment and install dependencies from `requirements.txt`.
- [ ] If GDAL fails to install via pip, install GDAL on your system first, or use a conda environment with `gdal` and `geopandas` from conda-forge.
