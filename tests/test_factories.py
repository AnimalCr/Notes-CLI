"""Тесты фабрик-замыканий."""

import pytest

from notes_cli.factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)

SAMPLE = [
    {
        "title": "Проект",
        "content": "Попытаться не вайбкодить",
        "tags": ["Python", "Работа"],
        "created_at": "2026-10-15",
    },
    {
        "title": "ИКМ-Декретка",
        "content": "Граф-НеГраф",
        "tags": ["учёба"],
        "created_at": "2026-11-10",
    },
]


def test_create_tag_filter_case_insensitive() -> None:
    pred = create_tag_filter("python")
    assert pred(SAMPLE[0]) is True
    assert pred(SAMPLE[1]) is False


def test_create_tag_filter_invalid_tags_type() -> None:
    pred = create_tag_filter("python")
    assert pred({"title": "Bad", "tags": "python"}) is False


def test_create_date_filter() -> None:
    pred = create_date_filter("2026-11-01")
    assert pred(SAMPLE[0]) is False
    assert pred(SAMPLE[1]) is True


def test_create_date_filter_invalid_note_date() -> None:
    pred = create_date_filter("2026-11-01")
    assert pred({"title": "Bad", "created_at": "not-a-date"}) is False


def test_create_date_filter_invalid_threshold() -> None:
    with pytest.raises(ValueError):
        create_date_filter("2026/11/01")


def test_create_keyword_search() -> None:
    pred = create_keyword_search("vibeкодить")
    assert pred(SAMPLE[0]) is False
    pred2 = create_keyword_search("вайбкодить")
    assert pred2(SAMPLE[0]) is True


def test_create_pipeline_composition() -> None:
    pipe = create_pipeline([create_date_filter("2026-10-01"), create_tag_filter("учёба")])
    result = pipe(SAMPLE)
    assert len(result) == 1
    assert result[0]["title"] == "ИКМ-Декретка"