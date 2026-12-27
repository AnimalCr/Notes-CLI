# notes-cli — Система управления заметками

Консольная утилита для загрузки, фильтрации, сортировки и анализа заметок в формате JSON. Проект разработан в рамках итоговой работы за 1 семестр курса «Программирование на Python».

- **Предметная область:** Система управления заметками (`list[dict]`, `.json`)
- **Репозиторий:** `https://github.com/AnimalCr/Notes-CLI` 
- **Автор:** `Караев Андрей`
- **Группа:** `ИТ-5`

---

## Возможности

- Загрузка заметок из JSON-файла через `@classmethod` (`NoteBook.from_json`, `NoteBook.from_notes_list`);
- Фильтрация по тегам (`--tag`), ключевому слову (`--keyword`) и дате создания (`--after-date`);
- Три режима работы:
  - `process` — фильтрация и сортировка по дате создания и заголовку;
  - `analyze` — поиск дубликатов названий и группировка по тегам;
  - `stats` — сводная статистика по количеству заметок, тегам и датам;
- Логирование одновременно в консоль и файл `data/app.log` (режим `a`) с уровнями `DEBUG` / `INFO` / `ERROR` и флагом `--verbose`;
- Обработка ошибок с понятными сообщениями и кодами выхода (`0` / `1` / `2` / `3`).

---

## Структура каталогов

```text
notes-cli/
├── README.md               # описание проекта, примеры запуска, таблица CLI
├── REPORT.md               # отчёт по проекту
├── LICENSE                 # лицензия MIT
├── requirements.txt        # зависимости (pytest, coverage)
├── .gitignore              # исключения Git
├── main.py                 # точка входа CLI
├── data/
│   └── notes.json          # пример входных данных (коммитится)
├── examples/
│   └── demo_usage.sh       # скрипт с примерами запуска
├── src/
│   └── notes_cli/
│       ├── __init__.py     # реэкспорт публичного API и __version__
│       ├── logger.py       # настройка логирования (консоль + data/app.log)
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py    # @log_calls, @count_calls, @measure_time
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py  # create_tag_filter, create_date_filter, create_keyword_search, create_pipeline
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py # NoteBook и аналитические функции
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py     # NotePipeline
└── tests/
    ├── __init__.py
    ├── test_factories.py   # тесты фабрик-замыканий
    ├── test_analyzers.py   # тесты NoteBook и аналитики
    └── test_pipeline.py    # тесты конвейера и CLI
```

---

## Установка

```bash
git clone https://github.com/AnimalCr/Notes-CLI
cd notes-cli
python -m venv .venv

# Linux:
source .venv/bin/activate
# Windows (Git Bash):
source .venv/Scripts/activate

pip install -r requirements.txt
```

---

## Формат входного файла

Входной файл должен представлять собой валидный JSON-массив объектов (`list[dict]`), где каждый объект описывает заметку с полями:

| Поле | Тип | Описание |
|---|---|---|
| `title` | `str` | Заголовок заметки |
| `content` | `str` | Основной текст заметки |
| `tags` | `list[str]` | Список тегов |
| `created_at` | `str` | Дата создания в формате `YYYY-MM-DD` |

Пример `data/notes.json`:

```json
[
  {
    "title": "Дедлайн проекта",
    "content": "Сделать CLI-утилиту для анализа заметок",
    "tags": ["работа", "python"],
    "created_at": "2026-10-15"
  },
  {
    "title": "Вайбкод",
    "content": "САМОСТОЯТЕЛЬНО написать код без Клода",
    "tags": ["учёба", "нейросеть"],
    "created_at": "2026-11-01"
  },
  {
    "title": "Рецепт блинчиков",
    "content": "Тесто и что-то там еще",
    "tags": ["дом", "кулинария"],
    "created_at": "2026-11-20"
  }
]
```

---

## Аргументы CLI

| Аргумент | Короткий | Обязательный | По умолчанию | Описание |
|---|---|:---:|---|---|
| `--input` | `-i` | Да | — | Путь к входному JSON-файлу с заметками |
| `--output` | `-o` | Нет | `data/output.json` | Путь к выходному JSON-файлу |
| `--mode` | — | Да | — | Режим работы: `process`, `analyze` или `stats` |
| `--tag` | — | Нет | `None` | Фильтрация заметок по тегу (без учёта регистра) |
| `--keyword` | — | Нет | `None` | Поиск ключевого слова в `title` или `content` |
| `--after-date` | — | Нет | `None` | Фильтр заметок с датой `created_at >= YYYY-MM-DD` |
| `--verbose` | — | Нет | `False` | Подробное логирование в консоль (уровень `DEBUG`) |
| `--help` | `-h` | Нет | — | Вывод справки по аргументам |

### Коды выхода

- `0` — успешное завершение работы;
- `1` — ошибка ввода-вывода (например, файл не найден);
- `2` — ошибка формата данных (битый JSON или неверная структура);
- `3` — непредвиденная ошибка.

---

## Примеры запуска

```bash
# 1. Фильтрация по тегу и сортировка по дате (режим process)
python main.py -i data/notes.json --mode process --tag python

# 2. Поиск по ключевому слову и группировка по тегам (режим analyze)
python main.py -i data/notes.json --mode analyze --keyword "проект"

# 3. Сводная статистика по заметкам после указанной даты (режим stats)
python main.py -i data/notes.json --mode stats --after-date 2026-11-01

# 4. Сохранение в указанный файл с подробным логированием (DEBUG)
python main.py -i data/notes.json -o data/output.json --mode process --verbose
```

---

## Тестирование и покрытие кода

```bash
# Запуск всех юнит-тестов
PYTHONPATH=src python -m pytest tests/ -v

# Запуск тестов с расчётом покрытия кода
PYTHONPATH=src python -m coverage run -m pytest tests/ -v
PYTHONPATH=src python -m coverage report -m
```

---

## Профилирование

```bash
# cProfile (топ функций по времени выполнения)
python -m cProfile -s cumulative main.py -i data/notes.json --mode process

# timeit (сравнение времени работы конвейера и статистики)
python -c "import sys, timeit; sys.path.insert(0, 'src'); from notes_cli import NoteBook, NotePipeline, create_tag_filter; notes=[{'title':f'N{i}','content':'text '*20,'tags':['python'],'created_at':'2026-11-01'} for i in range(2000)]; p=NotePipeline([create_tag_filter('python')]); print('process:', timeit.timeit(lambda: p.process(notes), number=30)); b=NoteBook.from_notes_list(notes); print('stats:', timeit.timeit(b, number=30))"
```