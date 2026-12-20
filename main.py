"""Точка входа CLI для HabitTracker."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from habit_tracker import (  # noqa: E402
    create_category_filter,
    process_habits,
)
from habit_tracker.logger import setup_logger  # noqa: E402

def main():
    parser = argparse.ArgumentParser(
        description="Трекер привычек"
    )

    parser.add_argument("--input", default="data/habits.json")
    parser.add_argument("--output", default="data/output.json")
    parser.add_argument(
        "--mode",
        choices=["all", "health", "study"],
        default="all"
    )
    parser.add_argument("--verbose", action="store_true")

    args = parser.parse_args()

    logger = setup_logger(args.verbose)

    filters = []

    if args.mode == "health":
        filters.append(create_category_filter("здоровье"))
    elif args.mode == "study":
        filters.append(create_category_filter("учёба"))

    try:
        habits = process_habits(
            args.input,
            args.output,
            filters
        )
        logger.info("Обработано привычек: %s", len(habits))
        logger.info("Результат сохранён: %s", args.output)

    except (FileNotFoundError, ValueError) as error:
        logger.error("Ошибка обработки: %s", error)


if __name__ == "__main__":
    main()