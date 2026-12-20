"""Конвейер обработки привычек: загрузка, фильтрация, расчёт, сохранение."""
import json
import logging
from pathlib import Path

from habit_tracker.analyzers.analyzers import calculate_longest_streak
from habit_tracker.factories.factories import create_pipeline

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


def process_habits(input_path, output_path, filters=None):
    """Загружает привычки, фильтрует, считает серии и сохраняет."""
    habits = load_habits(input_path)
    logger.debug("Загружено привычек: %d", len(habits))

    if filters:
        habits = create_pipeline(filters)(habits)
        logger.debug("После фильтров осталось: %d", len(habits))

    for habit in habits:
        habit["current_streak"] = calculate_longest_streak(habit)

    save_habits(habits, output_path)
    return habits