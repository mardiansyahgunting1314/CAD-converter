# Repository checklist

Use this list when setting up or polishing this project.

## Files you will likely change

- `converter.py`: `file_input` and output folder in the `if __name__ == "__main__"` block; layer naming if you need custom output names.
- `main.py`: `file_input`, `file_output`, and `epsg_awal` in the `if __name__ == "__main__"` block to match your CAD file and coordinate system.

## Git and large files

- [ ] Place `.dwg` / `.dxf` files next to the project locally as needed; they are listed in `.gitignore` so they are not committed by default.
- [ ] If large CAD files were committed before `.gitignore` existed, remove them from the index (keep the local file):  
  `git rm --cached -- <file>`  
  Then commit. Use Git Large File Storage (Git LFS) only if you intentionally need binaries on the remote.

## Environment

- [ ] Create a virtual environment and install dependencies from `requirements.txt`.
- [ ] If `GDAL` fails to install via pip, install GDAL on your system first, or use a conda environment with `gdal` and `geopandas` from conda-forge.

## Optional cleanup

- [ ] Add a license file if you plan to open-source the repo.
- [ ] Add CI (e.g. lint or smoke import) if you want automated checks.
