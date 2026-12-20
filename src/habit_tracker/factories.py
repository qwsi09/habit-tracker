"""Фабрики фильтров привычек."""


def current_streak(habit):
    """Считает текущую серию дней, заканчивающуюся последней датой."""
    from datetime import date, timedelta

    dates = {date.fromisoformat(value) for value in habit.get("dates", [])}
    today = date.today()

    # Если сегодня привычка ещё не отмечена, допускаем отметку за вчера.
    current_day = today if today in dates else today - timedelta(days=1)
    if current_day not in dates:
        return 0

    streak = 0
    while current_day in dates:
        streak += 1
        current_day -= timedelta(days=1)
    return streak


def weekly_frequency(habit):
    """Количество выполнений за последние 7 календарных дней."""
    from datetime import date, timedelta
    today = date.today()
    start = today - timedelta(days=6)
    count = 0
    for value in set(habit.get("dates", [])):
        day = date.fromisoformat(value)
        if start <= day <= today:
            count += 1
    return count


def create_streak_filter(min_streak):
    def filter_habits(habits):
        return [h for h in habits if current_streak(h) >= min_streak]
    filter_habits.__name__ = f"streak_filter({min_streak})"
    return filter_habits


def create_frequency_filter(min_per_week):
    def filter_habits(habits):
        return [h for h in habits if weekly_frequency(h) >= min_per_week]
    filter_habits.__name__ = f"frequency_filter({min_per_week})"
    return filter_habits


def create_category_filter(category):
    def filter_habits(habits):
        return [h for h in habits if h.get("category", "").lower() == category.lower()]
    filter_habits.__name__ = f"category_filter({category})"
    return filter_habits


def create_pipeline(filters):
    def run(habits):
        result = list(habits)
        for filter_function in filters:
            result = filter_function(result)
        return result
    return run
