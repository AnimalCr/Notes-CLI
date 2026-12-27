"""Настройка логирования с выводом в консоль и файл."""

from __future__ import annotations

import logging
from pathlib import Path

__all__ = ["setup_logging"]


def setup_logging(log_file: Path, verbose: bool = False) -> logging.Logger:
    """Настраивает логгер notes_cli (консоль + файл в режиме append)."""
    log_file.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("notes_cli")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()
    logger.propagate = False

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG if verbose else logging.INFO)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    return logger