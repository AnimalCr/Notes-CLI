"""Тесты NoteBook и аналитических функций."""

import json
from pathlib import Path

import pytest

from notes_cli.analyzers import (
    NoteBook,
    find_duplicate_titles,
    group_notes_by_tag,
    stats_by_date,
)


def test_notebook_from_notes_list_and_magic_methods() -> None:
    notes = [
        {"title": "A", "content": "1", "tags": ["t1"], "created_at": "2026-11-01"},
        {"title": "a", "content": "2", "tags": ["t2"], "created_at": "2026-11-01"},
    ]
    book = NoteBook.from_notes_list(notes)
    assert len(book) == 2
    assert "NoteBook(notes=2)" in str(book)
    assert len(list(book)) == 2


def test_notebook_from_json(tmp_path: Path) -> None:
    file_path = tmp_path / "notes.json"
    file_path.write_text(
        json.dumps([{"title": "T", "content": "C", "tags": [], "created_at": "2026-12-01"}]),
        encoding="utf-8",
    )
    book = NoteBook.from_json(file_path)
    assert len(book) == 1


def test_notebook_from_notes_list_invalid() -> None:
    with pytest.raises(ValueError):
        NoteBook.from_notes_list(["not-a-dict"])  # type: ignore[list-item]


def test_notebook_call_empty() -> None:
    book = NoteBook.from_notes_list([])
    stats = book()
    assert stats["total_notes"] == 0
    assert stats["duplicate_titles"] == []
    assert stats["counts_by_tag"] == {}
    assert stats["by_date"] == {}


def test_analytics_functions() -> None:
    notes = [
        {"title": "Note", "content": "x", "tags": ["a", "b"], "created_at": "2026-11-01"},
        {"title": "note", "content": "y", "tags": [], "created_at": "2026-11-02"},
    ]
    assert find_duplicate_titles(notes) == ["note"]
    grouped = group_notes_by_tag(notes)
    assert "a" in grouped and "без_тега" in grouped
    assert stats_by_date(notes) == {"2026-11-01": 1, "2026-11-02": 1}