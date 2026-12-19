from habit_tracker.decorators.decorators import measure_time, log_call


def test_measure_time_returns_result():
    @measure_time
    def add(a, b):
        return a + b

    assert add(2, 3) == 5


def test_measure_time_prints_time(capsys):
    @measure_time
    def example():
        return "ok"

    example()

    captured = capsys.readouterr()
    assert "Время выполнения example" in captured.out
    assert "сек." in captured.out


def test_measure_time_preserves_name():
    @measure_time
    def example():
        pass

    assert example.__name__ == "example"


def test_log_call_returns_result():
    @log_call
    def add(a, b):
        return a + b

    assert add(2, 3) == 5


def test_log_call_prints_function_name(capsys):
    @log_call
    def example():
        return "ok"

    example()

    captured = capsys.readouterr()
    assert "Вызвана функция: example" in captured.out


def test_log_call_preserves_name():
    @log_call
    def example():
        pass

    assert example.__name__ == "example"