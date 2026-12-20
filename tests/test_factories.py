from habit_tracker.factories import (
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    create_pipeline,
)


def test_streak_filter_passes():
    habit = {
        "name": "Зарядка",
        "dates": ["2026-12-01", "2026-12-02", "2026-12-03"]
    }

    filter_func = create_streak_filter(3)

    assert filter_func(habit) is True


def test_streak_filter_fails():
    habit = {
        "name": "Чтение",
        "dates": ["2026-12-01", "2026-12-03", "2026-12-05"]
    }

    filter_func = create_streak_filter(2)

    assert filter_func(habit) is False


def test_frequency_filter_passes():
    habit = {
        "name": "Спорт",
        "dates": ["2026-12-01", "2026-12-02", "2026-12-03"]
    }

    filter_func = create_frequency_filter(3)

    assert filter_func(habit) is True


def test_frequency_filter_fails():
    habit = {
        "name": "Чтение",
        "dates": ["2026-12-01"]
    }

    filter_func = create_frequency_filter(3)

    assert filter_func(habit) is False


def test_category_filter():
    habit = {
        "name": "Зарядка",
        "category": "здоровье",
        "dates": []
    }

    filter_func = create_category_filter("здоровье")

    assert filter_func(habit) is True


def test_pipeline():
    habits = [
        {"name": "Зарядка", "category": "здоровье", "dates": []},
        {"name": "Чтение", "category": "учёба", "dates": []},
    ]

    pipeline = create_pipeline([
        create_category_filter("здоровье")
    ])

    result = pipeline(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Зарядка"
