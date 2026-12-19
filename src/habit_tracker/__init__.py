from .analyzers import (
    HabitTracker,
    calculate_longest_streak,
    calculate_completion_percentage,
    get_habits_by_category,
)

from .factories import (
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    create_pipeline,
)

from .decorators import measure_time, log_call
from .pipeline import process_habits

__version__ = "1.0.0"

__all__ = [
    "HabitTracker",
    "calculate_longest_streak",
    "calculate_completion_percentage",
    "get_habits_by_category",
    "create_streak_filter",
    "create_frequency_filter",
    "create_category_filter",
    "create_pipeline",
    "measure_time",
    "log_call",
    "process_habits",
]