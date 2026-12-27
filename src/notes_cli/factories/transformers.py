"""Фабрики-замыкания и сборка конвейера фильтров для заметок."""

from __future__ import annotations

from datetime import date
from typing import Callable

Note = dict[str, object]
NotePredicate = Callable[[Note], bool]

__all__ = [
    "create_tag_filter",
    "create_date_filter",
    "create_keyword_search",
    "create_pipeline",
]


def _parse_iso_date(value: object) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value.strip())
    except ValueError:
        return None


def create_tag_filter(tag: str) -> NotePredicate:
    """Возвращает фильтр заметок по тегу ."""
    target = tag.strip().lower()

    def predicate(note: Note) -> bool:
        raw_tags = note.get("tags", [])
        if not isinstance(raw_tags, list):
            return False
        return target in {str(item).strip().lower() for item in raw_tags}

    return predicate


def create_date_filter(after_date: str) -> NotePredicate:
    """Возвращает фильтр заметок с датой создания >= after_date (YYYY-MM-DD)."""
    threshold = date.fromisoformat(after_date.strip())

    def predicate(note: Note) -> bool:
        created = _parse_iso_date(note.get("created_at"))
        return created is not None and created >= threshold

    return predicate


def create_keyword_search(keyword: str) -> NotePredicate:
    """Возвращает фильтр поиска ключевого слова в title или content."""
    needle = keyword.strip().lower()

    def predicate(note: Note) -> bool:
        if not needle:
            return True
        title = str(note.get("title", "")).lower()
        content = str(note.get("content", "")).lower()
        return needle in title or needle in content

    return predicate


def create_pipeline(filters: list[NotePredicate]) -> Callable[[list[Note]], list[Note]]:
    """Собирает композицию фильтров в единую функцию обработки списка заметок."""
    active_filters = list(filters)

    def pipeline(notes: list[Note]) -> list[Note]:
        current = [dict(note) for note in notes]
        for predicate in active_filters:
            current = [note for note in current if predicate(note)]
        return current

    return pipeline