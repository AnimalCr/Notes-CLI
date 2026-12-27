"""Конвейер обработки заметок: загрузка → фильтрация → сортировка → сохранение."""

from __future__ import annotations

import json
from pathlib import Path

from notes_cli.analyzers.analyzer import NoteBook
from notes_cli.decorators.tools import log_calls, measure_time
from notes_cli.factories.transformers import Note, NotePredicate, create_pipeline

__all__ = ["NotePipeline"]


class NotePipeline:
    """Выполняет полный цикл обработки заметок."""

    def __init__(self, filters: list[NotePredicate] | None = None) -> None:
        self._filters: list[NotePredicate] = list(filters or [])

    def add_filter(self, predicate: NotePredicate) -> "NotePipeline":
        """Добавляет фильтр в конвейер."""
        self._filters.append(predicate)
        return self

    @log_calls
    @measure_time
    def process(self, notes: list[Note]) -> list[Note]:
        """Фильтрует заметки и сортирует их по created_at и title."""
        runner = create_pipeline(self._filters)
        filtered = runner(notes)
        return sorted(
            filtered,
            key=lambda n: (
                str(n.get("created_at", "")),
                str(n.get("title", "")).lower(),
            ),
        )

    @log_calls
    @measure_time
    def run_from_file(self, input_path: Path, output_path: Path) -> list[Note]:
        """Загружает, обрабатывает и сохраняет заметки в JSON."""
        book = NoteBook.from_json(input_path)
        result = self.process(book.notes)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return result