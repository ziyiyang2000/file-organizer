"""Tests for FileOrganizer."""

from datetime import datetime
from pathlib import Path

from file_organizer.organizer import FileOrganizer


def test_organize_by_extension(tmp_path):
    (tmp_path / "photo.jpg").write_text("img")
    (tmp_path / "doc.pdf").write_text("pdf")
    (tmp_path / "notes.txt").write_text("txt")
    (tmp_path / "README").write_text("no ext")

    results = FileOrganizer(str(tmp_path)).organize_by_extension()
    assert len(results) == 4
    assert (tmp_path / "jpg" / "photo.jpg").exists()
    assert (tmp_path / "pdf" / "doc.pdf").exists()
    assert (tmp_path / "no_extension" / "README").exists()


def test_dry_run_does_not_create_folders_or_move_files(tmp_path):
    (tmp_path / "test.txt").write_text("data")
    organizer = FileOrganizer(str(tmp_path), dry_run=True)
    results = organizer.organize_by_extension()
    assert results == ["[DRY] test.txt -> txt/test.txt"]
    assert (tmp_path / "test.txt").exists()
    assert not (tmp_path / "txt").exists()


def test_does_not_overwrite_existing_files(tmp_path):
    dest = tmp_path / "txt"
    dest.mkdir()
    (dest / "report.txt").write_text("kept")
    (tmp_path / "report.txt").write_text("new")

    results = FileOrganizer(str(tmp_path)).organize_by_extension()
    assert results == ["report.txt -> txt/report-1.txt"]
    assert (dest / "report.txt").read_text() == "kept"
    assert (dest / "report-1.txt").read_text() == "new"


def test_skips_dotfiles_unless_requested(tmp_path):
    (tmp_path / ".gitignore").write_text("ignore")
    (tmp_path / "keep.txt").write_text("ok")

    results = FileOrganizer(str(tmp_path)).organize_by_extension()
    assert results == ["keep.txt -> txt/keep.txt"]
    assert (tmp_path / ".gitignore").exists()

    hidden = FileOrganizer(str(tmp_path), include_hidden=True).organize_by_extension()
    assert hidden == [".gitignore -> no_extension/.gitignore"]
    assert (tmp_path / "no_extension" / ".gitignore").exists()


def test_organize_by_date(tmp_path):
    path = tmp_path / "shot.jpg"
    path.write_text("img")
    timestamp = datetime(2026, 3, 15, 10, 0, 0).timestamp()
    import os
    os.utime(path, (timestamp, timestamp))

    results = FileOrganizer(str(tmp_path)).organize_by_date()
    assert results == ["shot.jpg -> 2026/03/shot.jpg"]
    assert (tmp_path / "2026" / "03" / "shot.jpg").exists()
