"""Точка входа CLI для системы управления заметками."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from notes_cli import (  # noqa: E402
    NoteBook,
    NotePipeline,
    create_date_filter,
    create_keyword_search,
    create_tag_filter,
    find_duplicate_titles,
    group_notes_by_tag,
    setup_logging,
)

EXIT_OK = 0
EXIT_IO_ERROR = 1
EXIT_DATA_ERROR = 2
EXIT_UNEXPECTED_ERROR = 3


def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="notes-cli",
        description="Консольная система управления, фильтрации и анализа заметок.",
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        type=Path,
        help="Путь к входному JSON-файлу с заметками",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("data/output.json"),
        help="Путь к выходному JSON-файлу (по умолчанию data/output.json)",
    )
    parser.add_argument(
        "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы: process, analyze или stats",
    )
    parser.add_argument("--tag", default=None, help="Фильтр заметок по тегу")
    parser.add_argument(
        "--keyword",
        default=None,
        help="Поиск ключевого слова в заголовке или тексте",
    )
    parser.add_argument(
        "--after-date",
        default=None,
        help="Фильтр заметок с датой created_at >= YYYY-MM-DD",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Включить подробное логирование (DEBUG)",
    )
    return parser


def _build_pipeline(args: argparse.Namespace) -> NotePipeline:
    pipeline = NotePipeline()
    if args.tag:
        pipeline.add_filter(create_tag_filter(args.tag))
    if args.keyword:
        pipeline.add_filter(create_keyword_search(args.keyword))
    if args.after_date:
        pipeline.add_filter(create_date_filter(args.after_date))
    return pipeline


def main(argv: list[str] | None = None) -> int:
    """Запускает CLI-утилиту и возвращает код выхода."""
    args = build_parser().parse_args(argv)
    logger = setup_logging(Path("data/app.log"), verbose=args.verbose)

    try:
        if not args.input.exists():
            logger.error("Входной файл не найден: %s", args.input)
            return EXIT_IO_ERROR

        book = NoteBook.from_json(args.input)
        logger.info("Загружено заметок: %d", len(book))

        pipeline = _build_pipeline(args)
        filtered_notes = pipeline.process(book.notes)

        if args.mode == "process":
            payload: object = filtered_notes
        elif args.mode == "analyze":
            payload = {
                "matched_notes": len(filtered_notes),
                "duplicate_titles": find_duplicate_titles(filtered_notes),
                "grouped_by_tag": group_notes_by_tag(filtered_notes),
            }
        else:
            filtered_book = NoteBook.from_notes_list(filtered_notes)
            payload = filtered_book()

        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        logger.info("Режим '%s' завершён. Результат: %s", args.mode, args.output)
        return EXIT_OK

    except (OSError, PermissionError) as exc:
        logger.error("Ошибка ввода-вывода: %s", exc)
        return EXIT_IO_ERROR
    except (ValueError, json.JSONDecodeError) as exc:
        logger.error("Ошибка формата данных: %s", exc)
        return EXIT_DATA_ERROR
    except Exception as exc:  # noqa: BLE001
        logger.error("Непредвиденная ошибка: %s", exc)
        return EXIT_UNEXPECTED_ERROR


if __name__ == "__main__":
    sys.exit(main())