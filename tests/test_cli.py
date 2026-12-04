from file_organizer.cli import main


def test_cli_dry_run_and_empty(tmp_path, capsys):
    (tmp_path / "notes.txt").write_text("hi")
    assert main([str(tmp_path), "--by", "extension", "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "dry run" in out
    assert "notes.txt -> txt/notes.txt" in out
    assert (tmp_path / "notes.txt").exists()
    assert not (tmp_path / "txt").exists()

    empty = tmp_path / "empty"
    empty.mkdir()
    assert main([str(empty)]) == 0
    assert "No files to organize" in capsys.readouterr().out


def test_cli_rejects_missing_directory(capsys):
    assert main(["/definitely/not/a/directory"]) == 1
    assert "not a valid directory" in capsys.readouterr().err
