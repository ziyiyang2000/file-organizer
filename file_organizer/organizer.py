"""Core file organization logic."""

import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import List, Optional


class FileOrganizer:
    def __init__(self, source_dir: str, dry_run: bool = False):
        self.source = Path(source_dir)
        self.dry_run = dry_run
        if not self.source.is_dir():
            raise ValueError(f"{source_dir} is not a valid directory")

    def organize_by_extension(self) -> List[str]:
        """Move files into folders named after their extension."""
        moved = []
        for item in self.source.iterdir():
            if item.is_file():
                ext = item.suffix.lower().lstrip(".") or "no_extension"
                target_dir = self.source / ext
                target_dir.mkdir(exist_ok=True)
                target = target_dir / item.name
                if self.dry_run:
                    moved.append(f"[DRY] {item.name} -> {ext}/{item.name}")
                else:
                    shutil.move(str(item), str(target))
                    moved.append(f"{item.name} -> {ext}/{item.name}")
        return moved

    def organize_by_date(self) -> List[str]:
        """Move files into year/month folders based on modification time."""
        moved = []
        for item in self.source.iterdir():
            if item.is_file():
                mtime = datetime.fromtimestamp(item.stat().st_mtime)
                year = str(mtime.year)
                month = f"{mtime.month:02d}"
                target_dir = self.source / year / month
                target_dir.mkdir(parents=True, exist_ok=True)
                target = target_dir / item.name
                if self.dry_run:
                    moved.append(f"[DRY] {item.name} -> {year}/{month}/{item.name}")
                else:
                    shutil.move(str(item), str(target))
                    moved.append(f"{item.name} -> {year}/{month}/{item.name}")
        return moved
