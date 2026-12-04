"""Core file organization logic."""

from datetime import datetime
from pathlib import Path
from typing import List
import shutil

from .utils import is_hidden, unique_destination


class FileOrganizer:
    def __init__(self, source_dir: str, dry_run: bool = False, include_hidden: bool = False):
        self.source = Path(source_dir)
        self.dry_run = dry_run
        self.include_hidden = include_hidden
        if not self.source.is_dir():
            raise ValueError(f"{source_dir} is not a valid directory")

    def _iter_files(self) -> List[Path]:
        files = []
        for item in sorted(self.source.iterdir(), key=lambda p: p.name):
            if not item.is_file():
                continue
            if is_hidden(item) and not self.include_hidden:
                continue
            files.append(item)
        return files

    def _move(self, item: Path, target_dir: Path) -> str:
        dest = unique_destination(target_dir / item.name)
        rel = dest.relative_to(self.source).as_posix()
        if self.dry_run:
            return f"[DRY] {item.name} -> {rel}"
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(item), str(dest))
        return f"{item.name} -> {rel}"

    def organize_by_extension(self) -> List[str]:
        """Move files into folders named after their extension."""
        moved = []
        for item in self._iter_files():
            ext = item.suffix.lower().lstrip(".") or "no_extension"
            moved.append(self._move(item, self.source / ext))
        return moved

    def organize_by_date(self) -> List[str]:
        """Move files into year/month folders based on modification time."""
        moved = []
        for item in self._iter_files():
            mtime = datetime.fromtimestamp(item.stat().st_mtime)
            target_dir = self.source / str(mtime.year) / f"{mtime.month:02d}"
            moved.append(self._move(item, target_dir))
        return moved
