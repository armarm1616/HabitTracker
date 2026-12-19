import json
from datetime import date, timedelta

class HabitTracker:
    def __init__(self, habits):
        self.habits = habits

    @classmethod
    def from_json(cls, path):
        with open(path, "r", encoding="utf-8") as file:
            habits = json.load(file)
        return cls(habits)

    @classmethod
    def from_habits_list(cls, habits):
        return cls(habits)

    def __len__(self):
        return len(self.habits)

    def __str__(self):
        return f"HabitTracker: {len(self.habits)} привычек"

    def __call__(self):
        return self.habits

    def __iter__(self):
        return iter(self.habits)


def calculate_longest_streak(habit):
    dates = sorted(set(date.fromisoformat(d) for d in habit["dates"]))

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
    today = date.today()
    week_ago = today - timedelta(days=6)

    completed = sum(
        1 for d in habit["dates"]
        if week_ago <= date.fromisoformat(d) <= today
    )

    goal = habit["goal_per_week"]

    if goal <= 0:
        return 0

    return min(completed / goal * 100, 100)


def get_habits_by_category(habits, category):
    return [
        habit for habit in habits
        if habit.get("category") == category
    ]