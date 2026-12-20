"""Фабрики-замыкания для фильтрации привычек."""
from datetime import date, timedelta


def create_streak_filter(min_streak):
    """Возвращает фильтр по минимальной длине серии выполнений подряд."""
    def streak_filter(habit):
        """Проверяет, что серия привычки не короче min_streak."""
        dates = sorted(set(date.fromisoformat(d) for d in habit["dates"]))

        if not dates:
            return False

        longest = 1
        current = 1

        for i in range(1, len(dates)):
            if dates[i] - dates[i - 1] == timedelta(days=1):
                current += 1
            else:
                current = 1

            longest = max(longest, current)

        return longest >= min_streak

    return streak_filter


def create_frequency_filter(min_per_week):
    """Возвращает фильтр по числу выполнений за последние 7 дней."""
    def frequency_filter(habit):
        """Проверяет, что за неделю выполнений не меньше min_per_week."""
        dates = sorted(set(date.fromisoformat(d) for d in habit["dates"]))

        if not dates:
            return False

        last_date = dates[-1]
        week_start = last_date - timedelta(days=6)

        count = sum(1 for d in dates if week_start <= d <= last_date)

        return count >= min_per_week

    return frequency_filter


def create_category_filter(category):
    """Возвращает фильтр по категории привычки."""
    def category_filter(habit):
        """Проверяет, что привычка относится к нужной категории."""
        return habit.get("category") == category

    return category_filter


def create_pipeline(filters):
    """Возвращает конвейер, который последовательно применяет фильтры."""
    def pipeline(habits):
        """Оставляет только привычки, прошедшие все фильтры."""
        result = habits

        for filter_func in filters:
            result = [habit for habit in result if filter_func(habit)]

        return result

    return pipeline
