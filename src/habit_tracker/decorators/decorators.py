"""Декораторы: логирование, подсчёт вызовов, замер времени, кэш."""
import functools
import logging
import time

logger = logging.getLogger("habit_tracker")


def log_calls(func):
    """Пишет в лог (DEBUG) имя вызываемой функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызвана функция: %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Считает вызовы функции в атрибуте call_count."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Пишет в лог (DEBUG) время выполнения функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.debug(
            "Время выполнения %s: %.6f сек.", func.__name__, elapsed
        )
        return result

    return wrapper


def cache_result(func):
    """Кэширует результат по аргументам (если они хешируемы)."""
    cache = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        try:
            if key in cache:
                wrapper.hits += 1
                return cache[key]
        except TypeError:
            return func(*args, **kwargs)

        wrapper.misses += 1
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    def cache_clear():
        cache.clear()
        wrapper.hits = 0
        wrapper.misses = 0

    wrapper.hits = 0
    wrapper.misses = 0
    wrapper.cache_clear = cache_clear
    return wrapper
