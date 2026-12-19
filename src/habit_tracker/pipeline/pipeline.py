import json

from habit_tracker.factories.factories import create_pipeline
from habit_tracker.analyzers.analyzers import calculate_longest_streak


def process_habits(input_path, output_path, filters=None):
    with open(input_path, "r", encoding="utf-8") as file:
        habits = json.load(file)

    if filters:
        filter_habits = create_pipeline(filters)
        habits = filter_habits(habits)

    for habit in habits:
        habit["current_streak"] = calculate_longest_streak(habit)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(habits, file, ensure_ascii=False, indent=4)

    return habits