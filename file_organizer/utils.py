"""Utility helpers."""

from pathlib import Path


def is_ignored(path: Path, patterns: list) -> bool:
    """Simple ignore check."""
    name = path.name
    for pattern in patterns:
        if pattern in name:
            return True
    return False
