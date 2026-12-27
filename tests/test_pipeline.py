"""Тесты NotePipeline и CLI-точки входа."""

import json
from pathlib import Path

from main import EXIT_DATA_ERROR, EXIT_IO_ERROR, EXIT_OK, main
from notes_cli.factories import create_tag_filter
from notes_cli.pipeline import NotePipeline


def test_pipeline_sorts_by_date_and_title() -> None:
    notes = [
        {"title": "B", "content": "", "tags": ["py"], "created_at": "2026-11-02"},
        {"title": "A", "content": "", "tags": ["py"], "created_at": "2026-11-02"},
        {"title": "C", "content": "", "tags": ["py"], "created_at": "2026-10-01"},
    ]
    pipe = NotePipeline([create_tag_filter("py")])
    result = pipe.process(notes)
    assert [n["title"] for n in result] == ["C", "A", "B"]


def test_cli_missing_file_returns_io_error(tmp_path: Path) -> None:
    code = main(["-i", str(tmp_path / "missing.json"), "--mode", "stats"])
    assert code == EXIT_IO_ERROR


def test_cli_invalid_json_returns_data_error(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{broken json", encoding="utf-8")
    code = main(["-i", str(bad), "--mode", "process"])
    assert code == EXIT_DATA_ERROR


def test_cli_modes_end_to_end(tmp_path: Path) -> None:
    inp = tmp_path / "notes.json"
    out = tmp_path / "out.json"
    inp.write_text(
        json.dumps(
            [
                {
                    "title": "Идея",
                    "content": "Python CLI",
                    "tags": ["python"],
                    "created_at": "2026-11-01",
                }
            ]
        ),
        encoding="utf-8",
    )
    assert main(["-i", str(inp), "-o", str(out), "--mode", "analyze", "--tag", "python"]) == EXIT_OK
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["matched_notes"] == 1