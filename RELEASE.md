# Release guide

This document explains how to prepare a GitHub Release for CAD Converter.

## Author and contributor policy

This repository is maintained and released by **Mardiansyah Gunting** only.
Release notes, the README, and the changelog should credit only this maintainer as the author/contributor.

## Prepare a release

1. Update `CHANGELOG.md`:
   - Move items from `Unreleased` into a new version section.
   - Add the release date in `YYYY-MM-DD` format.
   - Add the compare link at the bottom of the file.
2. Confirm the version in `CHANGELOG.md` follows Semantic Versioning (`MAJOR.MINOR.PATCH`).
3. Commit and push the changes.

## Create the GitHub Release

Use the GitHub web UI or GitHub CLI:

```bash
gh release create v0.1.0 \
  --title "v0.1.0" \
  --notes-file RELEASE_NOTES.md
```

Replace `v0.1.0` with the version being released.

## Release notes template

A reusable template is available at `.github/RELEASE_TEMPLATE.md`. Copy it to `RELEASE_NOTES.md`, fill in the changes, and verify the author line before publishing.
