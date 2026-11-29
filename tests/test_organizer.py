"""Basic tests for FileOrganizer."""

import tempfile
import os
from pathlib import Path
from file_organizer.organizer import FileOrganizer


def test_organize_by_extension():
    with tempfile.TemporaryDirectory() as tmp:
        # Create dummy files
        (Path(tmp) / "photo.jpg").write_text("img")
        (Path(tmp) / "doc.pdf").write_text("pdf")
        (Path(tmp) / "notes.txt").write_text("txt")

        organizer = FileOrganizer(tmp)
        results = organizer.organize_by_extension()
        assert len(results) == 3
        assert (Path(tmp) / "jpg" / "photo.jpg").exists()
        assert (Path(tmp) / "pdf" / "doc.pdf").exists()


def test_dry_run():
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "test.txt").write_text("data")
        organizer = FileOrganizer(tmp, dry_run=True)
        results = organizer.organize_by_extension()
        assert "[DRY]" in results[0]
        assert (Path(tmp) / "test.txt").exists()  # not moved
