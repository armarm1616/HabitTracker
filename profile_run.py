"""Профилирование HabitTracker: cProfile, timeit и сравнение режимов."""
import cProfile
import io
import json
import logging
import pstats
import sys
import tempfile
import timeit
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

import main as cli  # noqa: E402
from habit_tracker.analyzers.analyzers import (  # noqa: E402
    calculate_longest_streak,
)
from habit_tracker.decorators.decorators import cache_result  # noqa: E402
from habit_tracker.factories import (  # noqa: E402
    create_category_filter,
    create_streak_filter,
)

RESULTS_PATH = Path(
    sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "profile_results.txt"
)
HABITS_COUNT = 300
DATES_PER_HABIT = 200
lines = []


def out(text=""):
    """Печатает строку и сохраняет её для файла результатов."""
    print(text)
    lines.append(text)


def make_dataset(path):
    """Создаёт большой тестовый набор привычек."""
    start = date(2026, 1, 1)
    habits = []
    for number in range(HABITS_COUNT):
        habits.append({
            "name": f"habit{number}",
            "category": "здоровье" if number % 2 else "учёба",
            "goal_per_week": 5,
            "dates": [
                (start + timedelta(days=day * 2 - number % 2)).isoformat()
                for day in range(DATES_PER_HABIT)
            ],
        })
    path.write_text(json.dumps(habits, ensure_ascii=False), encoding="utf-8")
    return habits


parse_cached = cache_result(date.fromisoformat)


def streak_variant(habit, parse):
    """Считает самую длинную серию с заданной функцией разбора даты."""
    dates = sorted({parse(d) for d in habit["dates"]})
    if not dates:
        return 0
    longest = current = 1
    for i in range(1, len(dates)):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            current += 1
        else:
            current = 1
        longest = max(longest, current)
    return longest


def run_cli(mode, input_path, output_path):
    """Запускает CLI в указанном режиме."""
    cli.main(["-i", str(input_path), "-o", str(output_path), "-m", mode])


def profile_cprofile(input_path, output_path):
    """Профилирование режима process через cProfile (топ-5)."""
    out("=== 1. cProfile (режим process, топ-5 по общему времени) ===")
    profiler = cProfile.Profile()
    profiler.enable()
    run_cli("process", input_path, output_path)
    profiler.disable()
    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream)
    stats.sort_stats("tottime").print_stats(5)
    out(stream.getvalue().strip())


def profile_timeit(habits):
    """Замеры timeit для нескольких функций."""
    out()
    out("=== 2. timeit (1000 вызовов) ===")
    habit = habits[0]
    streak_filter = create_streak_filter(3)
    category_filter = create_category_filter("здоровье")
    cases = [
        ("calculate_longest_streak", lambda: calculate_longest_streak(habit)),
        ("create_streak_filter", lambda: streak_filter(habit)),
        ("create_category_filter", lambda: category_filter(habit)),
    ]
    for name, func in cases:
        total = timeit.timeit(func, number=1000)
        out(f"{name:28s} 1000 вызовов: {total:.4f} с, "
            f"один вызов: {total:.6f} мс")


def compare_modes(input_path, output_path):
    """Сравнение времени работы режимов CLI."""
    out()
    out("=== 3. Сравнение режимов (среднее из 5 запусков) ===")
    for mode in ("process", "analyze", "stats"):
        total = timeit.timeit(
            lambda m=mode: run_cli(m, input_path, output_path), number=5
        )
        out(f"{mode:8s} {total / 5:.4f} с")


def compare_optimization(habits):
    """Сравнение разбора дат: через кэш-декоратор и напрямую."""
    out()
    out("=== 4. Оптимизация: parse через @cache_result и напрямую "
        "(50 прогонов) ===")
    cached = timeit.timeit(
        lambda: [streak_variant(h, parse_cached) for h in habits],
        number=50,
    )
    direct = timeit.timeit(
        lambda: [streak_variant(h, date.fromisoformat) for h in habits],
        number=50,
    )
    out(f"через @cache_result:        {cached:.4f} с")
    out(f"напрямую date.fromisoformat: {direct:.4f} с")
    out(f"прямой вызов быстрее в {cached / direct:.1f} раза")


def main():
    """Выполняет все замеры и сохраняет результаты в файл."""
    logging.disable(logging.CRITICAL)
    with tempfile.TemporaryDirectory() as folder:
        input_path = Path(folder) / "big.json"
        output_path = Path(folder) / "out.json"
        habits = make_dataset(input_path)
        out(f"Данные: {HABITS_COUNT} привычек, "
            f"по {DATES_PER_HABIT} дат в каждой")
        out()
        profile_cprofile(input_path, output_path)
        profile_timeit(habits)
        compare_modes(input_path, output_path)
        compare_optimization(habits)

    RESULTS_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nРезультаты сохранены: {RESULTS_PATH}")


if __name__ == "__main__":
    main()
