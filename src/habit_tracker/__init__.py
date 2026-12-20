"""Пакет habit_tracker: анализ и обработка привычек."""
from .analyzers import (
    HabitTracker,
    calculate_completion_percentage,
    calculate_longest_streak,
    get_habits_by_category,
)
from .decorators import cache_result, count_calls, log_calls, measure_time
from .factories import (
    create_category_filter,
    create_frequency_filter,
    create_pipeline,
    create_streak_filter,
)
from .pipeline import process_habits

__version__ = "1.0.0"

__all__ = [
    "HabitTracker",
    "calculate_completion_percentage",
    "calculate_longest_streak",
    "get_habits_by_category",
    "cache_result",
    "count_calls",
    "log_calls",
    "measure_time",
    "create_category_filter",
    "create_frequency_filter",
    "create_pipeline",
    "create_streak_filter",
    "process_habits",
    "__version__",
]
