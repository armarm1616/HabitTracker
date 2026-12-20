"""Тесты декораторов."""
import logging

from habit_tracker.decorators.decorators import (
    cache_result,
    count_calls,
    log_calls,
    measure_time,
)


def test_measure_time_returns_result():
    @measure_time
    def add(a, b):
        return a + b

    assert add(2, 3) == 5


def test_measure_time_logs_time(caplog):
    @measure_time
    def example():
        return "ok"

    with caplog.at_level(logging.DEBUG, logger="habit_tracker"):
        example()

    assert "Время выполнения example" in caplog.text


def test_measure_time_preserves_name():
    @measure_time
    def example():
        pass

    assert example.__name__ == "example"


def test_log_calls_returns_result():
    @log_calls
    def add(a, b):
        return a + b

    assert add(2, 3) == 5


def test_log_calls_logs_function_name(caplog):
    @log_calls
    def example():
        return "ok"

    with caplog.at_level(logging.DEBUG, logger="habit_tracker"):
        example()

    assert "Вызвана функция: example" in caplog.text


def test_log_calls_preserves_name():
    @log_calls
    def example():
        pass

    assert example.__name__ == "example"


def test_count_calls_counts():
    @count_calls
    def example():
        return 1

    example()
    example()
    example()

    assert example.call_count == 3


def test_count_calls_preserves_name():
    @count_calls
    def example():
        pass

    assert example.__name__ == "example"


def test_cache_result_caches():
    calls = []

    @cache_result
    def square(x):
        calls.append(x)
        return x * x

    assert square(4) == 16
    assert square(4) == 16
    assert len(calls) == 1
    assert square.hits == 1
    assert square.misses == 1


def test_cache_result_unhashable_args():
    @cache_result
    def length(items):
        return len(items)

    assert length([1, 2, 3]) == 3


def test_cache_clear():
    @cache_result
    def double(x):
        return x * 2

    double(2)
    double.cache_clear()

    assert double.hits == 0
    assert double.misses == 0
