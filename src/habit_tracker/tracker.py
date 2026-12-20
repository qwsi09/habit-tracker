"""Класс для хранения и анализа привычек."""
import json
from pathlib import Path
from .decorators import log_calls, count_calls


class HabitTracker:
    def __init__(self, habits):
        self.habits = list(habits)
        self._validate()

    def _validate(self):
        for habit in self.habits:
            if not isinstance(habit, dict):
                raise ValueError("Каждая привычка должна быть словарём")
            if not habit.get("name"):
                raise ValueError("У привычки должно быть имя")
            if not isinstance(habit.get("dates", []), list):
                raise ValueError("Поле dates должно быть списком")
            if int(habit.get("goal_per_week", 0)) < 0:
                raise ValueError("Цель за неделю не может быть отрицательной")

    @classmethod
    def from_json(cls, path):
        path = Path(path)
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("В JSON должен находиться список привычек")
        return cls(data)

    @classmethod
    def from_habits_list(cls, habits):
        return cls(habits)

    def to_json(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump(self.habits, file, ensure_ascii=False, indent=2)

    def __len__(self):
        return len(self.habits)

    def __str__(self):
        return f"Трекер привычек: {len(self)} шт."

    def __iter__(self):
        return iter(self.habits)

    @log_calls
    @count_calls
    def by_category(self, category):
        return [h for h in self.habits
                if h.get("category", "").lower() == category.lower()]

    def longest_streak(self):
        from .factories import current_streak
        if not self.habits:
            return 0
        return max(current_streak(h) for h in self.habits)

    def completion_percent(self, habit):
        from .factories import weekly_frequency
        goal = int(habit.get("goal_per_week", 0))
        if goal == 0:
            return 0.0
        return min(100.0, weekly_frequency(habit) / goal * 100)

    def statistics(self):
        from .factories import current_streak
        if not self.habits:
            return "Привычек пока нет."
        lines = [f"Всего привычек: {len(self)}",
                 f"Самая длинная текущая серия: {self.longest_streak()} дн."]
        for habit in self.habits:
            percent = self.completion_percent(habit)
            lines.append(f"- {habit['name']}: серия {current_streak(habit)} дн., "
                         f"выполнение за неделю {percent:.0f}%")
        return "\\n".join(lines)

    @staticmethod
    def describe_habits(habits):
        if not habits:
            return "Подходящих привычек не найдено."
        return "\\n".join(
            f"- {h['name']} ({h.get('category', 'без категории')})"
            for h in habits
        )
