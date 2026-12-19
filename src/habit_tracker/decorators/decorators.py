from functools import wraps
import time


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start

        print(f"Время выполнения {func.__name__}: {elapsed:.6f} сек.")

        return result

    return wrapper


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызвана функция: {func.__name__}")
        return func(*args, **kwargs)

    return wrapper