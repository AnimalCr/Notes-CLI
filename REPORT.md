### Итоговый проект: `notes-cli` — Система управления заметками

> Разработка профессиональной консольной утилиты
> Курс «Программирование на Python»

---

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | `notes-cli` — Система управления заметками |
| Предметная область | Система управления заметками |
| Автор | Караев Андрей |
| Группа | ИТ-5 |
| Репозиторий | https://github.com/AnimalCr/Notes-CLI |
| Дата сдачи | 28.12.2026 |
| Версия | 1.0.0 |

---

## 2. Описание предметной области

### 2.1. Что делает проект

Консольное приложение для хранения, поиска, фильтрации, сортировки и анализа заметок. Пользователь хранит заметки в JSON-файле и может фильтровать их по тегам, ключевым словам и дате создания, а также находить дубликаты названий, группировать заметки по тегам и получать сводную статистику.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| `title` | `str` | Заголовок заметки |
| `content` | `str` | Основной текст заметки |
| `tags` | `list[str]` | Список тегов для категоризации |
| `created_at` | `str` | Дата создания заметки в формате ISO (`YYYY-MM-DD`) |

Формат входного файла: `.json` (`list[dict]`)

Обоснование выбора формата: данные представляют собой список записей с несколькими разнотипными полями (строки, списки тегов, даты), поэтому выбран структурированный формат JSON.

### 2.3. Пример входных данных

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
    "content": "САМОСТОЯТЕЛЬНО написать программу без Клауд кода",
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

## 3. Архитектура проекта

### 3.1. Структура каталогов

```text
notes-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   ├── notes.json
│   ├── output.json
│   └── app.log
├── examples/
│   └── demo_usage.sh
├── src/
│   └── notes_cli/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

### 3.2. Описание модулей

| Модуль | Назначение | Связь с ЛР |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации заметок | ЛР 8 |
| `decorators/` | Декораторы логирования, подсчёта вызовов и замера времени | ЛР 8 |
| `analyzers/` | Класс `NoteBook` с магическими методами и аналитическими функциями | ЛР 7, 9 |
| `pipeline/` | Класс-конвейер последовательной обработки заметок | ЛР 8 |
| `logger.py` | Настройка логирования (консоль + файл `data/app.log`) | ЛР 11 |
| `main.py` | CLI-интерфейс (`argparse`, коды выхода `0/1/2/3`) | ЛР 10 |
| `tests/` | Юнит-тесты (`pytest` + `coverage`) | ЛР 12 |

### 3.3. Реализованные компоненты

Фабрики-замыкания:
- `create_tag_filter(tag)` — фильтрация заметок по тегу без учёта регистра
- `create_date_filter(after_date)` — фильтрация заметок с датой создания `created_at >= after_date`
- `create_keyword_search(keyword)` — поиск ключевого слова в `title` или `content`
- `create_pipeline(filters)` — конвейерная фабрика, объединяющая список фильтров

Декораторы:
- `@log_calls` — логирование вызова и завершения функции на уровне `DEBUG`
- `@count_calls` — подсчёт количества вызовов функции в атрибуте `calls`
- `@measure_time` — замер времени выполнения функции в миллисекундах

**Класс-методы:**
- `NoteBook.from_json(path)` — загрузка книги заметок из JSON-файла
- `NoteBook.from_notes_list(notes)` — создание книги заметок из списка словарей

Магические методы:
- `__len__`, `__str__`, `__call__`, `__iter__`

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | `Path` | Путь к входному JSON-файлу |
| `--output` | `-o` | `Path` | Путь к выходному JSON-файлу (по умолчанию `data/output.json`) |
| `--mode` | — | `str` | Режим работы (`process`/`analyze`/`stats`) |
| `--verbose` | — | флаг | Подробный вывод (переключение уровня `DEBUG`/`INFO`) |
| `--tag` | — | `str` | Фильтрация заметок по тегу |
| `--keyword` | — | `str` | Поиск ключевого слова в заголовке или тексте |
| `--after-date` | — | `str` | Фильтр заметок с датой `created_at >= YYYY-MM-DD` |

---

## 4. Результаты тестирования

### 4.1. Сводка тестов

| Показатель | Значение |
|---|:---:|
| Всего тестов | 16 |
| Пройдено | 16 |
| Провалено | 0 |
| Покрытие кода | [процент, ≥ 75%] |

### 4.2. Вывод запуска тестов

```text
collected 16 items

tests/test_analyzers.py::test_notebook_from_notes_list_and_magic_methods PASSED              [  6%]
tests/test_analyzers.py::test_notebook_from_json PASSED                                      [ 12%]
tests/test_analyzers.py::test_notebook_from_notes_list_invalid PASSED                        [ 18%]
tests/test_analyzers.py::test_notebook_call_empty PASSED                                     [ 25%]
tests/test_analyzers.py::test_analytics_functions PASSED                                     [ 31%]
tests/test_factories.py::test_create_tag_filter_case_insensitive PASSED                      [ 37%]
tests/test_factories.py::test_create_tag_filter_invalid_tags_type PASSED                     [ 43%]
tests/test_factories.py::test_create_date_filter PASSED                                      [ 50%]
tests/test_factories.py::test_create_date_filter_invalid_note_date PASSED                    [ 56%]
tests/test_factories.py::test_create_date_filter_invalid_threshold PASSED                    [ 62%]
tests/test_factories.py::test_create_keyword_search PASSED                                   [ 68%]
tests/test_factories.py::test_create_pipeline_composition PASSED                             [ 75%]
tests/test_pipeline.py::test_pipeline_sorts_by_date_and_title PASSED                         [ 81%]
tests/test_pipeline.py::test_cli_missing_file_returns_io_error PASSED                        [ 87%]
tests/test_pipeline.py::test_cli_invalid_json_returns_data_error PASSED                      [ 93%]
tests/test_pipeline.py::test_cli_modes_end_to_end PASSED                                     [100%]

======================================= 16 passed in 0.04s ========================================

```

### 4.3. Отчёт о покрытии кода

```text
Name                                      Stmts   Miss  Cover   Missing
-----------------------------------------------------------------------
main.py                                      64     12    81%   13, 82, 84, 105, 113-114, 125-126, 1
30-132, 136
src\notes_cli\__init__.py                     7      0   100%
src\notes_cli\analyzers\__init__.py           2      0   100%
src\notes_cli\analyzers\analyzer.py          54      0   100%
src\notes_cli\decorators\__init__.py          2      0   100%
src\notes_cli\decorators\tools.py            33      0   100%
src\notes_cli\factories\__init__.py           2      0   100%
src\notes_cli\factories\transformers.py      44      2    95%   21, 58
src\notes_cli\logger.py                      20      0   100%
src\notes_cli\pipeline\__init__.py            2      0   100%
src\notes_cli\pipeline\processor.py          27      5    81%   44-51
tests\__init__.py                             0      0   100%
tests\test_analyzers.py                      31      0   100%
tests\test_factories.py                      30      0   100%
tests\test_pipeline.py                       25      0   100%
-----------------------------------------------------------------------
TOTAL                                       343     19    94%
```

### 4.4. Что покрывают тесты

| Модуль | Количество тестов | Что проверяется |
|---|:---:|---|
| Фабрики (`test_factories.py`) | 7 | фильтрация по тегу/дате/ключевому слову, композиция, невалидные даты и типы тегов |
| Класс-анализатор (`test_analyzers.py`) | 5 | `from_notes_list`, `from_json`, магические методы, пустой ввод, дубликаты и группировка |
| Конвейер и CLI (`test_pipeline.py`) | 4 | сортировка по дате и заголовку, код `1` (нет файла), код `2` (битый JSON), e2e-запуск |

---

## 5. Результаты профилирования

### 5.1. Профилирование через `cProfile`

Команда запуска:
```bash
python -m cProfile -s cumulative main.py -i data/notes.json --mode process
```

Топ-5 функций по времени выполнения:

| Функция | Вызовов | Общее время (сек) |
|---|:---:|:---:|
| __init__.py:1(<module>) | 8 | 0.034 |
| {built-in method builtins.exec} | 33/1 | 0.024 |
| main.py:1(<module>) | 1 | 0.024 |
| <frozen importlib._bootstrap>:1349(_find_and_load) | 44/5 | 0.022 |
| <frozen importlib._bootstrap>:1304(_find_and_load_unlocked) | 44/5 | 0.022 |

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мс) |
|---|:---:|:---:|
| [create_tag_filter] | 0.000257 | 0.000257 |
| [create_keyword_search] | 0.000277 | 0.000277 |

### 5.3. Сравнение режимов работы

| Режим | Время выполнения (сек) |
|---|:---:|
| `process` | 0.0075 |
| `analyze` | 0.0091 |
| `stats` | 0.0052 |

### 5.4. Узкое место и рекомендация по оптимизации

Найденное узкое место:
многократная нормализация строк/тегов внутри предикатов (strip().lower() и сборка set на каждой заметке) и копирование словарей в конвейере/группировке (create_pipeline, group_notes_by_tag), из-за чего analyze медленнее stats и process.

Рекомендации:
Рекомендация: предварительно нормализовать теги и даты при загрузке/инициализации (или кэшировать их), а в group_notes_by_tag хранить ссылки/индексы заметок вместо повторного dict(note) для каждого тега, если результат не мутируется.
---

---

## 6. Выводы

### 6.1. Что удалось

- Реализованы все 4 фабрики-замыкания, 3 декоратора (включая новый `@measure_time`), 2 класс-метода (`from_json`, `from_notes_list`) и магические методы `NoteBook`.
- Настроен CLI-интерфейс с 3 режимами (`process`, `analyze`, `stats`), специфичными аргументами, обработкой ошибок и кодами выхода `0/1/2/3`.
- Реализовано логирование одновременно в консоль и файл `data/app.log` (режим `a`) с переключением `DEBUG`/`INFO` через `--verbose`.
- Написано 16 юнит-тестов, покрывающих ядро, конвейер и граничные случаи.

### 6.2. Что не удалось / возникшие трудности

- При сборке пакета возникала ошибка импорта из-за опечатки в имени файла `processor.py` и ошибка `JSONDecodeError` при невалидном формате `data/notes.json` — обе проблемы найдены и исправлены.

### 6.3. Что можно улучшить в будущем

- Добавить поддержку форматов CSV и Markdown на вход и экспорт.
- Настроить CI/CD через GitHub Actions для автоматического прогона тестов при каждом `push`.
- Оформить пакет для установки через `pip` (`pyproject.toml` + `pip install -e .`).

---

## Приложение А. Примеры запуска

```bash
python main.py -i data/notes.json --mode process --tag python
python main.py -i data/notes.json --mode analyze --keyword "проект"
python main.py -i data/notes.json --mode stats --after-date 2026-11-01
python main.py -i data/notes.json -o data/output.json --mode process --verbose
```

## Приложение Б. Пример содержимого `data/app.log`

```text
2026-12-27 17:28:16 | ERROR    | notes_cli | Входной файл не найден: C:\Users\User\AppData\Local\Temp\pytest-of-User\pytest-10\test_cli_missing_file_returns_0\missing.json
2026-12-27 17:28:16 | ERROR    | notes_cli | Ошибка формата данных: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
2026-12-27 17:28:16 | INFO     | notes_cli | Загружено заметок: 1
2026-12-27 17:28:16 | DEBUG    | notes_cli | Вызов NotePipeline.process
2026-12-27 17:28:16 | DEBUG    | notes_cli | NotePipeline.process выполнен за 0.007 мс
2026-12-27 17:28:16 | DEBUG    | notes_cli | Завершён NotePipeline.process
2026-12-27 17:28:16 | INFO     | notes_cli | Режим 'analyze' завершён. Результат: C:\Users\User\AppData\Local\Temp\pytest-of-User\pytest-10\test_cli_modes_end_to_end0\out.json
2026-12-27 17:28:32 | INFO     | notes_cli | Загружено заметок: 3
2026-12-27 17:28:32 | DEBUG    | notes_cli | Вызов NotePipeline.process
2026-12-27 17:28:32 | DEBUG    | notes_cli | NotePipeline.process выполнен за 0.011 мс
2026-12-27 17:28:32 | DEBUG    | notes_cli | Завершён NotePipeline.process
2026-12-27 17:28:32 | INFO     | notes_cli | Режим 'process' завершён. Результат: data\output.json data/app.log
```

## Приложение В. История коммитов

```text
c9d6f61 (HEAD -> main, origin/main) merge: merge feature/docs into main
|\
| * dce8a9e (feature/docs) docs: add README, REPORT and profiling benchmarks
|/
*   d4ae53a merge: merge feature/cli-and-tests into main
|\
| * 0bc317c (feature/cli-and-tests) test: add unit tests for factories, analyzer, pipeline and CLI
| * 1fb299a feat: add argparse CLI with process, analyze and stats modes
|/
*   23dccd4 merge: merge feature/core-pipeline into main
|\
| * b0344ed (feature/core-pipeline) feat: implement note pipeline and call/log decorators
| * ed73ba1 feat: add note book analyzer and closure filter factories
|/
* a7733e6 chore: initialize repository and gitignore
```

---

*Отчёт подготовлен в рамках итогового проекта курса «Программирование на Python».*
