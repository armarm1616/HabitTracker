"""Тесты граничных случаев, режимов CLI и конвейера."""
import json
from datetime import date, timedelta

import pytest

import main as cli
from habit_tracker.analyzers import (
    HabitTracker,
    calculate_completion_percentage,
)
from habit_tracker.pipeline import (
    analyze_habits,
    build_filters,
    calculate_stats,
    process_habits,
)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def sample_habits():
    return [
        {
            "name": "A",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": ["2026-12-01", "2026-12-02", "2026-12-03"],
        },
        {
            "name": "B",
            "category": "учёба",
            "goal_per_week": 3,
            "dates": ["2026-12-01"],
        },
    ]


def test_completion_zero_goal():
    habit = {"dates": [date.today().isoformat()], "goal_per_week": 0}

    assert calculate_completion_percentage(habit) == 0


def test_completion_capped_at_100():
    today = date.today()
    habit = {
        "dates": [(today - timedelta(days=i)).isoformat() for i in range(5)],
        "goal_per_week": 2,
    }

    assert calculate_completion_percentage(habit) == 100


def test_from_json_loads_file(tmp_path):
    path = tmp_path / "habits.json"
    write_json(path, sample_habits())

    tracker = HabitTracker.from_json(path)

    assert len(tracker) == 2


def test_from_json_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        HabitTracker.from_json(tmp_path / "missing.json")


def test_process_invalid_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{bad", encoding="utf-8")

    with pytest.raises(ValueError):
        process_habits(path, tmp_path / "out.json")


def test_process_empty_list(tmp_path):
    path = tmp_path / "empty.json"
    output = tmp_path / "out.json"
    write_json(path, [])

    result = process_habits(path, output)

    assert result == []
    assert json.loads(output.read_text(encoding="utf-8")) == []


def test_build_filters_empty():
    assert build_filters() == []


def test_build_filters_all_options():
    filters = build_filters("здоровье", 2, 3)

    assert len(filters) == 3


def test_calculate_stats_empty():
    stats = calculate_stats([])

    assert stats["total"] == 0
    assert stats["best_habit"] is None


def test_calculate_stats_values():
    stats = calculate_stats(sample_habits())

    assert stats["total"] == 2
    assert stats["average_streak"] == 2.0
    assert stats["best_habit"] == "A"


def test_analyze_habits_fields():
    result = analyze_habits(sample_habits())

    assert result[0]["name"] == "A"
    assert result[0]["longest_streak"] == 3
    assert "completion_percent" in result[0]


def test_cli_process_mode(tmp_path):
    path = tmp_path / "in.json"
    output = tmp_path / "out.json"
    write_json(path, sample_habits())

    code = cli.main(
        ["-i", str(path), "-o", str(output), "-m", "process",
         "--category", "здоровье"]
    )

    saved = json.loads(output.read_text(encoding="utf-8"))
    assert code == 0
    assert len(saved) == 1


def test_cli_analyze_mode_verbose(tmp_path):
    path = tmp_path / "in.json"
    output = tmp_path / "out.json"
    write_json(path, sample_habits())

    code = cli.main(
        ["-i", str(path), "-o", str(output), "-m", "analyze", "-v"]
    )

    assert code == 0
    assert len(json.loads(output.read_text(encoding="utf-8"))) == 2


def test_cli_stats_mode_min_streak(tmp_path):
    path = tmp_path / "in.json"
    output = tmp_path / "out.json"
    write_json(path, sample_habits())

    code = cli.main(
        ["-i", str(path), "-o", str(output), "-m", "stats",
         "--min-streak", "2"]
    )

    saved = json.loads(output.read_text(encoding="utf-8"))
    assert code == 0
    assert saved["total"] == 1


def test_cli_missing_file_exit_code(tmp_path):
    code = cli.main(
        ["-i", str(tmp_path / "nope.json"), "-o",
         str(tmp_path / "out.json"), "-m", "process"]
    )

    assert code == 1


def test_cli_bad_data_exit_code(tmp_path):
    path = tmp_path / "in.json"
    write_json(path, [{"name": "X"}])

    code = cli.main(
        ["-i", str(path), "-o", str(tmp_path / "out.json"), "-m", "process"]
    )

    assert code == 3


def test_cli_invalid_mode_exit_code(tmp_path):
    with pytest.raises(SystemExit) as error:
        cli.main(
            ["-i", "a.json", "-o", "b.json", "-m", "unknown"]
        )

    assert error.value.code == 2
