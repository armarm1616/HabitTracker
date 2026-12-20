from datetime import date, timedelta

from habit_tracker.analyzers import (
    HabitTracker,
    calculate_longest_streak,
    calculate_completion_percentage,
    get_habits_by_category,
)


def test_tracker_length():
    tracker = HabitTracker.from_habits_list([
        {"name": "Зарядка", "dates": []},
        {"name": "Чтение", "dates": []},
    ])

    assert len(tracker) == 2


def test_tracker_string():
    tracker = HabitTracker.from_habits_list([])

    assert str(tracker) == "HabitTracker: 0 привычек"


def test_tracker_call():
    habits = [{"name": "Зарядка", "dates": []}]
    tracker = HabitTracker.from_habits_list(habits)

    assert tracker() == habits


def test_tracker_iteration():
    habits = [{"name": "Зарядка", "dates": []}]
    tracker = HabitTracker.from_habits_list(habits)

    assert list(tracker) == habits


def test_longest_streak():
    habit = {
        "dates": ["2026-12-01", "2026-12-02", "2026-12-03",
                  "2026-12-05"]
    }

    assert calculate_longest_streak(habit) == 3


def test_empty_streak():
    habit = {"dates": []}

    assert calculate_longest_streak(habit) == 0


def test_completion_percentage():
    today = date.today()

    habit = {
        "dates": [
            (today - timedelta(days=1)).isoformat(),
            today.isoformat()
        ],
        "goal_per_week": 4
    }

    assert calculate_completion_percentage(habit) == 50


def test_habits_by_category():
    habits = [
        {"name": "Зарядка", "category": "здоровье"},
        {"name": "Чтение", "category": "учёба"},
    ]

    result = get_habits_by_category(habits, "здоровье")

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"
