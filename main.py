"""Точка входа CLI для HabitTracker."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from habit_tracker.logger import setup_logger  # noqa: E402
from habit_tracker.pipeline import (  # noqa: E402
    analyze_habits,
    build_filters,
    calculate_stats,
    load_habits,
    process_habits,
    save_habits,
)
from habit_tracker.factories import create_pipeline  # noqa: E402

EXIT_OK = 0
EXIT_FILE_ERROR = 1
EXIT_DATA_ERROR = 3


def build_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="HabitTracker: анализ и обработка привычек"
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="путь к входному JSON-файлу"
    )
    parser.add_argument(
        "-o", "--output", required=True,
        help="путь к выходному JSON-файлу"
    )
    parser.add_argument(
        "-m", "--mode", required=True,
        choices=["process", "analyze", "stats"],
        help="режим: process, analyze или stats"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="подробный вывод (уровень DEBUG)"
    )
    parser.add_argument(
        "--category", help="оставить только привычки этой категории"
    )
    parser.add_argument(
        "--min-streak", type=int,
        help="минимальная длина серии выполнений"
    )
    parser.add_argument(
        "--min-frequency", type=int,
        help="минимум выполнений за последние 7 дней"
    )
    return parser


def run(args, logger):
    """Выполняет выбранный режим работы."""
    filters = build_filters(
        args.category, args.min_streak, args.min_frequency
    )

    if args.mode == "process":
        habits = process_habits(args.input, args.output, filters)
        logger.info("Обработано привычек: %d", len(habits))
    else:
        habits = load_habits(args.input)
        if filters:
            habits = create_pipeline(filters)(habits)

        if args.mode == "analyze":
            result = analyze_habits(habits)
            for item in result:
                logger.info(
                    "%s: серия %d, выполнение %s%%",
                    item["name"],
                    item["longest_streak"],
                    item["completion_percent"],
                )
        else:
            result = calculate_stats(habits)
            logger.info("Статистика: %s", result)

        save_habits(result, args.output)

    logger.info("Результат сохранён: %s", args.output)


def main(argv=None):
    """Запускает программу и возвращает код выхода."""
    args = build_parser().parse_args(argv)
    logger = setup_logger(args.verbose)
    logger.debug("Аргументы: %s", vars(args))

    try:
        run(args, logger)
    except FileNotFoundError as error:
        logger.error("Файл не найден: %s", error)
        return EXIT_FILE_ERROR
    except OSError as error:
        logger.error("Ошибка работы с файлом: %s", error)
        return EXIT_FILE_ERROR
    except (ValueError, KeyError, TypeError) as error:
        logger.error("Некорректные данные: %r", error)
        return EXIT_DATA_ERROR

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
