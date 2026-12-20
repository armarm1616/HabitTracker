"""Настройка логирования приложения."""
import logging
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parents[2] / "data" / "app.log"


def setup_logger(verbose=False):
    """Создаёт логгер с выводом в консоль и в файл data/app.log."""
    logger = logging.getLogger("habit_tracker")
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(LOG_PATH, mode="a", encoding="utf-8")
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
