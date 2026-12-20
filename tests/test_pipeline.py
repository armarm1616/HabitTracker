import json

import pytest

from habit_tracker.pipeline import process_habits
from habit_tracker.factories import create_category_filter


def test_process_habits_loads_data(tmp_path):
    input_file = tmp_path / "input.json"
    output_file = tmp_path / "output.json"

    habits = [
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": ["2026-12-01", "2026-12-02", "2026-12-03"]
        }
    ]

    input_file.write_text(
        json.dumps(habits, ensure_ascii=False),
        encoding="utf-8"
    )

    result = process_habits(input_file, output_file)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"


def test_process_habits_saves_output(tmp_path):
    input_file = tmp_path / "input.json"
    output_file = tmp_path / "output.json"

    habits = [
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 7,
            "dates": ["2026-12-01"]
        }
    ]

    input_file.write_text(
        json.dumps(habits, ensure_ascii=False),
        encoding="utf-8"
    )

    process_habits(input_file, output_file)

    saved_data = json.loads(output_file.read_text(encoding="utf-8"))

    assert saved_data[0]["name"] == "Чтение"


def test_process_habits_filters_data(tmp_path):
    input_file = tmp_path / "input.json"
    output_file = tmp_path / "output.json"

    habits = [
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": ["2026-12-01"]
        },
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 7,
            "dates": ["2026-12-01"]
        }
    ]

    input_file.write_text(
        json.dumps(habits, ensure_ascii=False),
        encoding="utf-8"
    )

    filters = [create_category_filter("здоровье")]

    result = process_habits(input_file, output_file, filters)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"


def test_process_habits_calculates_streak(tmp_path):
    input_file = tmp_path / "input.json"
    output_file = tmp_path / "output.json"

    habits = [
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": ["2026-12-01", "2026-12-02", "2026-12-03"]
        }
    ]

    input_file.write_text(
        json.dumps(habits, ensure_ascii=False),
        encoding="utf-8"
    )

    result = process_habits(input_file, output_file)

    assert result[0]["current_streak"] == 3


def test_process_habits_missing_file(tmp_path):
    input_file = tmp_path / "missing.json"
    output_file = tmp_path / "output.json"

    with pytest.raises(FileNotFoundError):
        process_habits(input_file, output_file)
