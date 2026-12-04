"""Utility helpers."""

from pathlib import Path
from typing import List


def is_hidden(path: Path) -> bool:
    """True for dotfiles such as .gitignore or .DS_Store."""
    return path.name.startswith(".")


def unique_destination(target: Path) -> Path:
    """Return target, or target with a numeric suffix if that path already exists."""
    if not target.exists():
        return target
    stem, suffix = target.stem, target.suffix
    n = 1
    while True:
        candidate = target.with_name(f"{stem}-{n}{suffix}")
        if not candidate.exists():
            return candidate
        n += 1


def is_ignored(path: Path, patterns: List[str]) -> bool:
    """Simple substring ignore check."""
    name = path.name
    for pattern in patterns:
        if pattern in name:
            return True
    return False
