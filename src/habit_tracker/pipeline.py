"""Класс последовательной обработки привычек."""
from .decorators import measure_time


class HabitPipeline:
    def __init__(self, filters):
        self.filters = list(filters)

    @measure_time
    def process(self, habits):
        result = list(habits)
        for filter_function in self.filters:
            result = filter_function(result)
        return sorted(result, key=lambda habit: habit["name"].lower())

    def __len__(self):
        return len(self.filters)

    def __iter__(self):
        return iter(self.filters)
