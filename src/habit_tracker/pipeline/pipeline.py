"""Конвейер обработки привычек: загрузка, фильтрация, расчёт, сохранение."""
import json
import logging
from pathlib import Path

from habit_tracker.analyzers.analyzers import (
    calculate_completion_percentage,
    calculate_longest_streak,
)

from habit_tracker.decorators.decorators import log_calls, measure_time

from habit_tracker.factories.factories import (
    create_category_filter,
    create_frequency_filter,
    create_pipeline,
    create_streak_filter,
)

logger = logging.getLogger("habit_tracker")


def load_habits(input_path):
    """Читает список привычек из JSON-файла."""
    path = Path(input_path)
    logger.debug("Чтение файла: %s", path)
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_habits(habits, output_path):
    """Сохраняет список привычек в JSON-файл."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(habits, file, ensure_ascii=False, indent=4)
    logger.debug("Файл записан: %s", path)


@log_calls
@measure_time
def process_habits(input_path, output_path, filters=None):
    """Загружает привычки, фильтрует, считает серии и сохраняет."""
    habits = load_habits(input_path)
    logger.debug("Загружено привычек: %d", len(habits))

    if filters:
        habits = create_pipeline(filters)(habits)
        logger.debug("После фильтров осталось: %d", len(habits))

    if not habits:
        logger.warning("После фильтрации не осталось привычек")

    for habit in habits:
        habit["current_streak"] = calculate_longest_streak(habit)

    save_habits(habits, output_path)
    return habits


def build_filters(category=None, min_streak=None, min_frequency=None):
    """Собирает список фильтров по заданным параметрам."""
    filters = []
    if category:
        filters.append(create_category_filter(category))
    if min_streak:
        filters.append(create_streak_filter(min_streak))
    if min_frequency:
        filters.append(create_frequency_filter(min_frequency))
    return filters


def analyze_habits(habits):
    """Возвращает серию и процент выполнения для каждой привычки."""
    return [
        {
            "name": habit["name"],
            "longest_streak": calculate_longest_streak(habit),
            "completion_percent": round(
                calculate_completion_percentage(habit), 1
            ),
        }
        for habit in habits
    ]


def calculate_stats(habits):
    """Считает общую статистику по списку привычек."""
    if not habits:
        return {
            "total": 0,
            "average_streak": 0,
            "average_completion": 0,
            "best_habit": None,
        }

    details = analyze_habits(habits)
    best = max(details, key=lambda item: item["longest_streak"])
    return {
        "total": len(details),
        "average_streak": round(
            sum(d["longest_streak"] for d in details) / len(details), 2
        ),
        "average_completion": round(
            sum(d["completion_percent"] for d in details) / len(details), 1
        ),
        "best_habit": best["name"],
    }
