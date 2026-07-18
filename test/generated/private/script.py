#!/usr/bin/env python3
"""
Rename PNG files to:
IMGYYYYMMDDHHMM.png

Example:
IMG202509071334.png

Usage:
    python rename_png.py

The script will ask for:
- Folder path (leave empty to use the current folder)
- Year
- Month
- Day
- Hour
- Starting minute

Each subsequent PNG file increments the minute by 1.
If the minute exceeds 59, the hour/day/month/year roll over automatically.
"""

from pathlib import Path
import re
from datetime import datetime, timedelta
def is_already_renamed(file: Path) -> bool:
    """
    Returns True if filename matches:
    IMGYYYYMMDDHHMM.png
    Example: IMG202509071334.png
    """
    return bool(re.fullmatch(r"IMG\d{12}\.png", file.name))

def get_png_files(folder: Path) -> list[Path]:
    """Return PNG files sorted by filename."""
    return sorted(folder.glob("*.png"))


def rename_files(
    files: list[Path],
    start_time: datetime,
) -> None:
    """Rename PNG files sequentially."""
    current_time = start_time

    for file in files:
        # Skip files already following the required naming pattern
        if is_already_renamed(file):
            print(f"Skipped (already renamed): {file.name}")
            continue
        
        new_name = f"IMG{current_time.strftime('%Y%m%d%H%M')}.png"
        new_path = file.with_name(new_name)

        if new_path.exists() and new_path != file:
            print(f"Skipped (already exists): {new_name}")
        else:
            file.rename(new_path)
            print(f"{file.name} -> {new_name}")

        current_time += timedelta(minutes=1)


def main() -> None:
    folder_input = input("Folder path (leave empty for current folder): ").strip()

    folder = Path(folder_input) if folder_input else Path.cwd()

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder.")
        return

    files = get_png_files(folder)

    if not files:
        print("No PNG files found.")
        return

    year = int(input("Year (YYYY): "))
    month = int(input("Month (MM): "))
    day = int(input("Day (DD): "))
    hour = int(input("Hour (0-23): "))
    minute = int(input("Starting Minute (0-59): "))

    start_time = datetime(year, month, day, hour, minute)

    rename_files(files, start_time)

    print(f"\nDone! Renamed {len(files)} file(s).")


if __name__ == "__main__":
    main()