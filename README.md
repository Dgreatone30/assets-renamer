# Asset Renamer (`assets-renamer`)

A small Python command-line utility that cleans up messy asset and screenshot filenames and prefixes them with today's date (`YYYY-MM-DD`).

## What It Does
- Converts filenames to lowercase and replaces spaces, underscores, and special characters with hyphens (`-`).
- Collapses repeated hyphens and trims leading/trailing hyphens.
- Adds today's date prefix (avoiding duplicate prefixes if already present).
- Supports `--dry-run` to preview renames before modifying files.

## How to Run

Preview changes without renaming files:
```bash
python3 renamer.py /path/to/folder --dry-run