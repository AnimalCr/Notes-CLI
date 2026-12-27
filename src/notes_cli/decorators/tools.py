"""Декораторы для логирования, подсчёта вызовов и замера времени."""

from __future__ import annotations

import functools
import logging
import time
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])

__all__ = ["log_calls", "count_calls", "measure_time"]


def log_calls(func: F) -> F:
    """Логирует вызов и завершение функции на уровне DEBUG."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger = logging.getLogger("notes_cli")
        logger.debug("Вызов %s", func.__qualname__)
        result = func(*args, **kwargs)
        logger.debug("Завершён %s", func.__qualname__)
        return result

    return wrapper 


def count_calls(func: F) -> F:
    """Подсчитывает количество вызовов функции в атрибуте calls."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.calls += 1  
        return func(*args, **kwargs)

    wrapper.calls = 0  
    return wrapper 

def measure_time(func: F) -> F:
    """Замеряет время выполнения функции в миллисекундах."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger = logging.getLogger("notes_cli")
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            logger.debug("%s выполнен за %.3f мс", func.__qualname__, elapsed_ms)

    return wrapper