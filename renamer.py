import re
import sys
from datetime import date
from pathlib import Path


def clean_filename_stem(raw_name: str) -> str:
    """Turn messy names like 'Screen Shot 2026 (Final).PNG' into 'screen-shot-2026-final'."""
    cleaned = raw_name.strip().lower()
    cleaned = cleaned.replace(" ", "-").replace("_", "-")
    cleaned = re.sub(r"[^a-z0-9-]", "-", cleaned)
    cleaned = re.sub(r"-+", "-", cleaned).strip("-")
    return cleaned or "untitled-asset"


def rename_assets_in_folder(folder_path: str, dry_run: bool = False) -> None:
    target_dir = Path(folder_path).expanduser().resolve()

    if not target_dir.exists() or not target_dir.is_dir():
        print(f"Error: Folder not found -> {target_dir}")
        return

    today_prefix = date.today().isoformat()
    renamed_count = 0

    for item in sorted(target_dir.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue

        ext = item.suffix.lower()
        clean_stem = clean_filename_stem(item.stem)

        if clean_stem.startswith(today_prefix):
            new_name = f"{clean_stem}{ext}"
        else:
            new_name = f"{today_prefix}-{clean_stem}{ext}"

        new_path = target_dir / new_name

        if item.name == new_name:
            continue

        if new_path.exists():
            print(f"Skipped (target exists): {item.name} -> {new_name}")
            continue

        if dry_run:
            print(f"[DRY RUN] {item.name}  --->  {new_name}")
        else:
            item.rename(new_path)
            print(f"[RENAMED] {item.name}  --->  {new_name}")
            renamed_count += 1

    if not dry_run:
        print(f"\nDone. Total files renamed: {renamed_count}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 renamer.py /path/to/folder [--dry-run]")
        sys.exit(1)

    folder_arg = sys.argv[1]
    is_dry_run = "--dry-run" in sys.argv[2:]
    rename_assets_in_folder(folder_arg, dry_run=is_dry_run)


if __name__ == "__main__":
    main()