"""Пакет notes_cli — консольная система управления заметками."""

from notes_cli.analyzers import (
    NoteBook,
    find_duplicate_titles,
    group_notes_by_tag,
    stats_by_date,
)
from notes_cli.decorators import count_calls, log_calls, measure_time
from notes_cli.factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)
from notes_cli.logger import setup_logging
from notes_cli.pipeline import NotePipeline

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "NoteBook",
    "NotePipeline",
    "setup_logging",
    "log_calls",
    "count_calls",
    "measure_time",
    "create_tag_filter",
    "create_date_filter",
    "create_keyword_search",
    "create_pipeline",
    "find_duplicate_titles",
    "group_notes_by_tag",
    "stats_by_date",
]