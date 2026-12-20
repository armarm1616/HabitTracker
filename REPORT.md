# Итоговый проект: HabitTracker

> Разработка профессиональной консольной утилиты
> Курс «Программирование на Python»

---

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | HabitTracker — трекер привычек |
| Предметная область | Отслеживание и анализ привычек |
| Автор | Мурадян Арман |
| Группа | ИТ-3 |
| Репозиторий | https://github.com/armarm1616/HabitTracker |
| Дата сдачи | 21.12.2026 |
| Версия | 1.0.0 |

---

## 2. Описание предметной области

### 2.1. Что делает проект

HabitTracker — консольное приложение для отслеживания выполнения привычек. Пользователь хранит привычки в JSON-файле и может фильтровать их по категории, длине серии и частоте выполнения, считать самую длинную серию и процент выполнения недельной цели, а также получать общую статистику. Утилита предназначена для тех, кто хочет анализировать свою регулярность прямо из терминала.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| name | str | название привычки, например «Чтение» |
| category | str | категория привычки |
| goal_per_week | int | цель: сколько раз в неделю выполнять |
| dates | list[str] | даты выполнения в формате ГГГГ-ММ-ДД |

Формат входного файла: `.json`

Обоснование выбора формата: данные представляют собой записи с разнотипными полями (строки, числа, список дат), поэтому выбран формат JSON.

### 2.3. Пример входных данных

```json
[
  {
    "name": "Чтение",
    "category": "учёба",
    "goal_per_week": 7,
    "dates": ["2026-12-15", "2026-12-16", "2026-12-18", "2026-12-20", "2026-12-21"]
  }
]
```

---

## 3. Архитектура проекта

### 3.1. Структура каталогов

```text
HabitTracker/
├── main.py
├── profile_run.py
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pytest.ini
├── .gitignore
├── data/
│   ├── habits.json
│   ├── profile_before.txt
│   ├── profile_results.txt
│   ├── output.json        (в .gitignore)
│   └── app.log            (в .gitignore)
├── examples/
│   └── demo_usage.sh
├── src/
│   └── habit_tracker/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── factories.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── decorators.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzers.py
│       └── pipeline/
│           ├── __init__.py
│           └── pipeline.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_analyzers.py
    ├── test_decorators.py
    ├── test_pipeline.py
    └── test_edge_cases.py
```

### 3.2. Описание модулей

| Модуль | Назначение | Связь с ЛР |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации привычек | ЛР 8 |
| `decorators/` | Декораторы логирования, подсчёта вызовов, замера времени, кэша | ЛР 8 |
| `analyzers/` | Класс HabitTracker с магическими методами и функции анализа | ЛР 7, 9 |
| `pipeline/` | Конвейер: загрузка, фильтрация, расчёт, сохранение; режимы analyze и stats | ЛР 8 |
| `logger.py` | Настройка логирования (консоль и файл) | ЛР 11 |
| `main.py` | CLI-интерфейс | ЛР 10 |
| `tests/` | Юнит-тесты | ЛР 12 |
| `profile_run.py` | Профилирование | ЛР 11 |

### 3.3. Реализованные компоненты

Фабрики-замыкания:
- `create_streak_filter(min_streak)` — фильтр по длине серии выполнений подряд;
- `create_frequency_filter(min_per_week)` — фильтр по частоте за последние 7 дней;
- `create_category_filter(category)` — фильтр по категории;
- `create_pipeline(filters)` — конвейерная фабрика, последовательно применяет фильтры.

Декораторы:
- `@log_calls` — запись вызова функции в лог (DEBUG);
- `@count_calls` — подсчёт вызовов функции;
- `@measure_time` — запись времени выполнения в лог (DEBUG);
- `@cache_result` — собственный декоратор: кэширование результата по аргументам.

Класс-методы:
- `HabitTracker.from_json(path)` — создание объекта из JSON-файла;
- `HabitTracker.from_habits_list(habits)` — создание объекта из списка привычек.

Магические методы: `__len__`, `__str__`, `__call__`, `__iter__`.

Функции анализа: `calculate_longest_streak`, `calculate_completion_percentage`, `get_habits_by_category`, `analyze_habits`, `calculate_stats`.

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | str | путь к входному JSON-файлу |
| `--output` | `-o` | str | путь к выходному JSON-файлу |
| `--mode` | `-m` | str | режим работы (`process`/`analyze`/`stats`) |
| `--verbose` | `-v` | флаг | подробный вывод (DEBUG) |
| `--category` | — | str | оставить привычки только этой категории |
| `--min-streak` | — | int | минимальная длина серии |
| `--min-frequency` | — | int | минимум выполнений за последние 7 дней |

Коды выхода: 0 — успех, 1 — ошибка файла, 2 — неверные аргументы, 3 — некорректные данные.

---

## 4. Результаты тестирования

### 4.1. Сводка тестов

| Показатель | Значение |
|---|:---:|
| Всего тестов | 47 |
| Пройдено | 47 |
| Провалено | 0 |
| Покрытие кода | 99% |

### 4.2. Вывод запуска тестов

```text
=============================================================================== test session starts ===============================================================================
platform win32 -- Python 3.14.5, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\arman\OneDrive\Документы\HabitTracker\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\arman\OneDrive\Документы\HabitTracker
configfile: pytest.ini
testpaths: tests
plugins: cov-7.1.0
collected 47 items                                                                                                                                                                 

tests/test_analyzers.py::test_tracker_length PASSED                                                                                                                          [  2%]
tests/test_analyzers.py::test_tracker_string PASSED                                                                                                                          [  4%]
tests/test_analyzers.py::test_tracker_call PASSED                                                                                                                            [  6%]
tests/test_analyzers.py::test_tracker_iteration PASSED                                                                                                                       [  8%]
tests/test_analyzers.py::test_longest_streak PASSED                                                                                                                          [ 10%]
tests/test_analyzers.py::test_empty_streak PASSED                                                                                                                            [ 12%]
tests/test_analyzers.py::test_completion_percentage PASSED                                                                                                                   [ 14%]
tests/test_analyzers.py::test_habits_by_category PASSED                                                                                                                      [ 17%]
tests/test_decorators.py::test_measure_time_returns_result PASSED                                                                                                            [ 19%]
tests/test_decorators.py::test_measure_time_logs_time PASSED                                                                                                                 [ 21%]
tests/test_decorators.py::test_measure_time_preserves_name PASSED                                                                                                            [ 23%]
tests/test_decorators.py::test_log_calls_returns_result PASSED                                                                                                               [ 25%]
tests/test_decorators.py::test_log_calls_logs_function_name PASSED                                                                                                           [ 27%]
tests/test_decorators.py::test_log_calls_preserves_name PASSED                                                                                                               [ 29%]
tests/test_decorators.py::test_count_calls_counts PASSED                                                                                                                     [ 31%]
tests/test_decorators.py::test_count_calls_preserves_name PASSED                                                                                                             [ 34%]
tests/test_decorators.py::test_cache_result_caches PASSED                                                                                                                    [ 36%]
tests/test_decorators.py::test_cache_result_unhashable_args PASSED                                                                                                           [ 38%]
tests/test_decorators.py::test_cache_clear PASSED                                                                                                                            [ 40%]
tests/test_edge_cases.py::test_completion_zero_goal PASSED                                                                                                                   [ 42%]
tests/test_edge_cases.py::test_completion_capped_at_100 PASSED                                                                                                               [ 44%]
tests/test_edge_cases.py::test_from_json_loads_file PASSED                                                                                                                   [ 46%]
tests/test_edge_cases.py::test_from_json_missing_file PASSED                                                                                                                 [ 48%]
tests/test_edge_cases.py::test_process_invalid_json PASSED                                                                                                                   [ 51%]
tests/test_edge_cases.py::test_process_empty_list PASSED                                                                                                                     [ 53%]
tests/test_edge_cases.py::test_build_filters_empty PASSED                                                                                                                    [ 55%]
tests/test_edge_cases.py::test_build_filters_all_options PASSED                                                                                                              [ 57%]
tests/test_edge_cases.py::test_calculate_stats_empty PASSED                                                                                                                  [ 59%]
tests/test_edge_cases.py::test_calculate_stats_values PASSED                                                                                                                 [ 61%]
tests/test_edge_cases.py::test_analyze_habits_fields PASSED                                                                                                                  [ 63%]
tests/test_edge_cases.py::test_cli_process_mode PASSED                                                                                                                       [ 65%]
tests/test_edge_cases.py::test_cli_analyze_mode_verbose PASSED                                                                                                               [ 68%]
tests/test_edge_cases.py::test_cli_stats_mode_min_streak PASSED                                                                                                              [ 70%]
tests/test_edge_cases.py::test_cli_missing_file_exit_code PASSED                                                                                                             [ 72%]
tests/test_edge_cases.py::test_cli_bad_data_exit_code PASSED                                                                                                                 [ 74%]
tests/test_edge_cases.py::test_cli_invalid_mode_exit_code PASSED                                                                                                             [ 76%]
tests/test_factories.py::test_streak_filter_passes PASSED                                                                                                                    [ 78%]
tests/test_factories.py::test_streak_filter_fails PASSED                                                                                                                     [ 80%]
tests/test_factories.py::test_frequency_filter_passes PASSED                                                                                                                 [ 82%]
tests/test_factories.py::test_frequency_filter_fails PASSED                                                                                                                  [ 85%]
tests/test_factories.py::test_category_filter PASSED                                                                                                                         [ 87%]
tests/test_factories.py::test_pipeline PASSED                                                                                                                                [ 89%]
tests/test_pipeline.py::test_process_habits_loads_data PASSED                                                                                                                [ 91%]
tests/test_pipeline.py::test_process_habits_saves_output PASSED                                                                                                              [ 93%]
tests/test_pipeline.py::test_process_habits_filters_data PASSED                                                                                                              [ 95%]
tests/test_pipeline.py::test_process_habits_calculates_streak PASSED                                                                                                         [ 97%]
tests/test_pipeline.py::test_process_habits_missing_file PASSED                                                                                                              [100%]

=============================================================================== 47 passed in 0.43s ================================================================================
```

### 4.3. Отчёт о покрытии кода

```text
Name                                         Stmts   Miss  Cover   Missing
--------------------------------------------------------------------------
src\habit_tracker\__init__.py                    6      0   100%
src\habit_tracker\analyzers\__init__.py          2      0   100%
src\habit_tracker\analyzers\analyzers.py        48      0   100%
src\habit_tracker\decorators\__init__.py         2      0   100%
src\habit_tracker\decorators\decorators.py      49      0   100%
src\habit_tracker\factories\__init__.py          2      0   100%
src\habit_tracker\factories\factories.py        36      2    94%   12, 37
src\habit_tracker\logger.py                     17      0   100%
src\habit_tracker\pipeline\__init__.py           2      0   100%
src\habit_tracker\pipeline\pipeline.py          49      0   100%
--------------------------------------------------------------------------
TOTAL                                          213      2    99%

```

### 4.4. Что покрывают тесты

| Модуль | Количество тестов | Что проверяется |
|---|:---:|---|
| Фабрики (`test_factories.py`) | 6 | фильтры по серии, частоте, категории, конвейер |
| Декораторы (`test_decorators.py`) | 11 | подсчёт вызовов, кэш, логирование, сохранение метаданных |
| Класс-анализатор (`test_analyzers.py`) | 8 | магические методы, серии, процент выполнения |
| Конвейер (`test_pipeline.py`) | 5 | загрузка, фильтрация, сохранение, расчёт серий |
| Граничные случаи и CLI (`test_edge_cases.py`) | 17 | пустой список, битый JSON, несуществующий файл, цель равна 0, режимы CLI, коды выхода |

---

## 5. Результаты профилирования

Профилирование выполнено скриптом `profile_run.py` на тестовом наборе из 300 привычек по 200 дат в каждой. Полные результаты лежат в `data/profile_before.txt` (до оптимизации) и `data/profile_results.txt` (после).

### 5.1. Профилирование через `cProfile`

Команда запуска: `python profile_run.py`

Топ-5 функций по внутреннему времени, режим `process`, до оптимизации:

| Функция | Вызовов | Общее время (сек) |
|---|:---:|:---:|
| `calculate_longest_streak` | 300 | 0.109 |
| `decorators.py: wrapper` (`@cache_result`) | 60000 | 0.073 |
| `json encoder: _iterencode_list` | 128403 / 67503 | 0.060 |
| `TextIOWrapper.write` | 67502 | 0.034 |
| `json.dump` | 1 | 0.031 |

Топ-5 после оптимизации:

| Функция | Вызовов | Общее время (сек) |
|---|:---:|:---:|
| `calculate_longest_streak` | 300 | 0.102 |
| `json encoder: _iterencode_list` | 128403 / 67503 | 0.077 |
| `TextIOWrapper.write` | 67502 | 0.043 |
| `json.dump` | 1 | 0.040 |
| `json encoder: _iterencode_dict` | 67500 | 0.027 |

Общее число вызовов функций: 704 117 до оптимизации и 643 317 после.

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мс) |
|---|:---:|:---:|
| `calculate_longest_streak` | 0.3630 | 0.363 |
| `create_streak_filter` | 0.4151 | 0.415 |
| `create_category_filter` | 0.0001 | 0.0001 |

### 5.3. Сравнение режимов работы

| Режим | До оптимизации (сек) | После оптимизации (сек) |
|---|:---:|:---:|
| `process` | 0.1892 | 0.1484 |
| `analyze` | 0.1866 | 0.1596 |
| `stats` | 0.1900 | 0.1474 |

### 5.4. Узкое место и рекомендация по оптимизации

Найденное узкое место: в профиле до оптимизации вторым по времени шла обёртка `@cache_result`, которая применялась к функции разбора даты `parse_date`. Она вызывалась 60 000 раз, а сам разбор даты через `date.fromisoformat` очень быстрый, поэтому накладные расходы на построение ключа кэша превышали выгоду. Отдельное сравнение показало, что разбор через `@cache_result` занимает 17.30 с, а прямой вызов `date.fromisoformat` — 5.13 с (в 3.4 раза быстрее), после оптимизации повторный замер дал 12.70 с и 4.12 с (в 3.1 раза).

Выполненная оптимизация: убран `@cache_result` с `parse_date`. Результат: на 60 000 вызовов меньше, исчезла обёртка из топ-5, режимы работы ускорились (process: 0.189 → 0.148 с, analyze: 0.187 → 0.160 с, stats: 0.190 → 0.147 с).

Рекомендация: кэширование стоит применять к дорогим функциям (чтение файлов, тяжёлые вычисления), а для дешёвых операций вроде разбора даты оно замедляет работу. Для больших файлов дальнейшее ускорение возможно за счёт более быстрой сериализации JSON, так как `json.dump` и его внутренние функции занимают заметную долю времени.

---

## 6. Выводы

### 6.1. Что удалось

- Реализованы 3 фабрики-замыкания и `create_pipeline`, 2 класс-метода, магические методы и 4 декоратора (в том числе собственный `@cache_result`).
- Реализован CLI с тремя режимами (`process`, `analyze`, `stats`), специфичными аргументами, `--verbose` и кодами выхода.
- Логирование в консоль и файл с уровнями DEBUG, INFO, WARNING, ERROR; все `print` в `src/` заменены на `logging`.
- 47 юнит-тестов, все проходят, включая граничные случаи.
- Профилирование через cProfile и timeit с найденной и устранённой проблемой.

### 6.2. Что не удалось / возникшие трудности

- Первая версия кэша для разбора дат оказалась медленнее прямого вызова, обнаружить это удалось только после профилирования.
- Возникли трудности при работе с Git на диске, синхронизируемом с OneDrive (ошибка удаления пустой папки ветки).

### 6.3. Что можно улучшить в будущем

- Добавить поддержку CSV на вход.
- Настроить CI/CD через GitHub Actions для автозапуска тестов.
- Оформить пакет для установки через `pip` (`pyproject.toml`).

---

## Приложение А. Примеры запуска

```bash
python main.py -i data/habits.json -o data/output.json -m process --category здоровье
python main.py -i data/habits.json -o data/output.json -m analyze
python main.py -i data/habits.json -o data/output.json -m stats --min-streak 2
python main.py -i data/habits.json -o data/output.json -m process --min-frequency 3 -v
```

## Приложение Б. Пример содержимого `data/app.log`

```text
2026-12-21 02:45:59,420 - INFO - Обработано привычек: 2
2026-12-21 02:45:59,420 - INFO - Результат сохранён: data/output.json
2026-12-21 02:46:28,763 - INFO - Зарядка: серия 3, выполнение 100.0%
2026-12-21 02:46:28,764 - INFO - Чтение: серия 2, выполнение 71.4%
2026-12-21 02:46:28,764 - INFO - Медитация: серия 1, выполнение 66.7%
2026-12-21 02:46:28,766 - INFO - Результат сохранён: data/output.json
2026-12-21 02:46:54,630 - INFO - Статистика: {'total': 2, 'average_streak': 2.5, 'average_completion': 85.7, 'best_habit': 'Зарядка'}
2026-12-21 02:46:54,633 - INFO - Результат сохранён: data/output.json
2026-12-21 02:47:18,346 - DEBUG - Аргументы: {'input': 'data/habits.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': True, 'category': None, 'min_streak': None, 'min_frequency': 3}
2026-12-21 02:47:18,347 - DEBUG - Вызвана функция: process_habits
2026-12-21 02:47:18,347 - DEBUG - Чтение файла: data\habits.json
2026-12-21 02:47:18,348 - DEBUG - Загружено привычек: 3
2026-12-21 02:47:18,348 - DEBUG - После фильтров осталось: 2
2026-12-21 02:47:18,350 - DEBUG - Файл записан: data\output.json
2026-12-21 02:47:18,351 - DEBUG - Время выполнения process_habits: 0.003272 сек.
2026-12-21 02:47:18,351 - INFO - Обработано привычек: 2
2026-12-21 02:47:18,351 - INFO - Результат сохранён: data/output.json
2026-12-21 02:47:32,258 - ERROR - Файл не найден: [Errno 2] No such file or directory: 'data\\net.json'
```

## Приложение В. История коммитов

```text
* 8878d56 (HEAD -> main, origin/main) style: add docstrings, fix PEP8 and update demo data
* e29be11 docs: rewrite README and REPORT
* 2720cad perf: add profiling script and remove slow cache from parse_date
* bc6a268 test: add edge cases, CLI modes and exit code tests
* ec5cbab feat: add logging levels and decorators count_calls, cache_result
* f652453 feat: add process/analyze/stats modes, filters args and exit codes
* dbb136b refactor: use pathlib and debug logging in pipeline
* eb85568 fix: make project runnable after clone without PYTHONPATH
* 0cac41c docs: improve report formatting and content
* 4851759 docs: complete project report
* 06f34c4 chore: add MIT license
* 103af37 chore: add project dependencies
* f71a451 (origin/feature/documentation, feature/documentation) docs: improve project documentation
* 666d41a (origin/feature/examples, feature/examples) Add usage example
* f201b2c Initial project structure
```

---