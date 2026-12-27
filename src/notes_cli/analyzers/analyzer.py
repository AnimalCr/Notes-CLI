"""Книга заметок и функции аналитики."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterator

from notes_cli.decorators.tools import count_calls, log_calls

Note = dict[str, object]

__all__ = [
    "NoteBook",
    "find_duplicate_titles",
    "group_notes_by_tag",
    "stats_by_date",
]


def find_duplicate_titles(notes: list[Note]) -> list[str]:
    """Возвращает список повторяющихся названий заметок."""
    counts = Counter(
        str(note.get("title", "")).strip().lower()
        for note in notes
        if str(note.get("title", "")).strip()
    )
    return sorted(title for title, count in counts.items() if count > 1)


def group_notes_by_tag(notes: list[Note]) -> dict[str, list[Note]]:
    """Группирует заметки по тегам."""
    grouped: dict[str, list[Note]] = defaultdict(list)
    for note in notes:
        raw_tags = note.get("tags", [])
        if not isinstance(raw_tags, list) or not raw_tags:
            grouped["без_тега"].append(dict(note))
            continue
        for tag in raw_tags:
            normalized = str(tag).strip().lower()
            grouped[normalized].append(dict(note))
    return dict(grouped)


def stats_by_date(notes: list[Note]) -> dict[str, int]:
    """Возвращает количество заметок по дате создания (created_at)."""
    counts: Counter[str] = Counter()
    for note in notes:
        created_at = str(note.get("created_at", "unknown")).strip() or "unknown"
        counts[created_at] += 1
    return dict(sorted(counts.items()))


class NoteBook:
    """Коллекция заметок с альтернативными конструкторами и аналитикой."""

    def __init__(self, notes: list[Note] | None = None) -> None:
        self._notes: list[Note] = [dict(n) for n in (notes or [])]

    @property
    def notes(self) -> list[Note]:
        return [dict(n) for n in self._notes]

    @classmethod
    def from_notes_list(cls, notes: list[Note]) -> "NoteBook":
        """Альтернативный конструктор из списка словарей."""
        if not isinstance(notes, list) or not all(isinstance(item, dict) for item in notes):
            raise ValueError("Ожидался список словарей (list[dict])")
        return cls(notes)

    @classmethod
    def from_json(cls, path: Path) -> "NoteBook":
        """Альтернативный конструктор из JSON-файла."""
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls.from_notes_list(data)

    def __len__(self) -> int:
        return len(self._notes)

    def __iter__(self) -> Iterator[Note]:
        return iter(self._notes)

    def __str__(self) -> str:
        return f"NoteBook(notes={len(self._notes)})"

    @log_calls
    @count_calls
    def __call__(self) -> dict[str, object]:
        """Возвращает сводную статистику по книге заметок."""
        grouped = group_notes_by_tag(self._notes)
        return {
            "total_notes": len(self._notes),
            "duplicate_titles": find_duplicate_titles(self._notes),
            "counts_by_tag": {tag: len(items) for tag, items in grouped.items()},
            "by_date": stats_by_date(self._notes),
        }