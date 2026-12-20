"""Класс HabitTracker и функции анализа привычек."""
import json
from datetime import date, timedelta
from pathlib import Path

from habit_tracker.decorators.decorators import cache_result, count_calls


@cache_result
def parse_date(text):
    """Преобразует строку YYYY-MM-DD в дату (результат кэшируется)."""
    return date.fromisoformat(text)


class HabitTracker:
    """Коллекция привычек с магическими методами."""

    def __init__(self, habits):
        """Сохраняет список привычек."""
        self.habits = habits

    @classmethod
    def from_json(cls, path):
        """Создаёт объект из JSON-файла."""
        with Path(path).open("r", encoding="utf-8") as file:
            habits = json.load(file)
        return cls(habits)

    @classmethod
    def from_habits_list(cls, habits):
        """Создаёт объект из списка привычек."""
        return cls(habits)

    def __len__(self):
        """Возвращает количество привычек."""
        return len(self.habits)

    def __str__(self):
        """Возвращает текстовое представление."""
        return f"HabitTracker: {len(self.habits)} привычек"

    def __call__(self):
        """Возвращает список привычек."""
        return self.habits

    def __iter__(self):
        """Позволяет перебирать привычки."""
        return iter(self.habits)


@count_calls
def calculate_longest_streak(habit):
    """Возвращает самую длинную серию выполнений подряд."""
    dates = sorted({parse_date(d) for d in habit["dates"]})

    if not dates:
        return 0

    longest = 1
    current = 1

    for i in range(1, len(dates)):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            current += 1
        else:
            current = 1

        longest = max(longest, current)

    return longest


def calculate_completion_percentage(habit):
    """Возвращает процент выполнения недельной цели (0-100)."""
    today = date.today()
    week_ago = today - timedelta(days=6)

    completed = sum(
        1 for d in habit["dates"]
        if week_ago <= parse_date(d) <= today
    )

    goal = habit["goal_per_week"]

    if goal <= 0:
        return 0

    return min(completed / goal * 100, 100)


def get_habits_by_category(habits, category):
    """Возвращает привычки указанной категории."""
    return [
        habit for habit in habits
        if habit.get("category") == category
    ]