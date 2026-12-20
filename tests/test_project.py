import json
import tempfile
import unittest
from pathlib import Path
import sys
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from habit_tracker import HabitTracker, HabitPipeline
from habit_tracker.factories import (
    create_streak_filter, create_frequency_filter,
    create_category_filter, create_pipeline
)
from habit_tracker.decorators import count_calls


TODAY = date.today()
SAMPLE = [
    {"name": "Чтение", "category": "учёба", "goal_per_week": 7,
     "dates": [(TODAY - timedelta(days=i)).isoformat() for i in (2, 1, 0)]},
    {"name": "Зарядка", "category": "здоровье", "goal_per_week": 5,
     "dates": [(TODAY - timedelta(days=i)).isoformat() for i in (1, 0)]},
]


class TestFactories(unittest.TestCase):
    def test_category_filter(self):
        self.assertEqual(len(create_category_filter("учёба")(SAMPLE)), 1)

    def test_category_filter_case(self):
        self.assertEqual(len(create_category_filter("УЧЁБА")(SAMPLE)), 1)

    def test_streak_filter(self):
        self.assertEqual(len(create_streak_filter(2)(SAMPLE)), 2)

    def test_streak_filter_no_match(self):
        self.assertEqual(create_streak_filter(5)(SAMPLE), [])

    def test_frequency_filter(self):
        self.assertEqual(len(create_frequency_filter(0)(SAMPLE)), 2)

    def test_pipeline_factory(self):
        result = create_pipeline([create_category_filter("здоровье")])(SAMPLE)
        self.assertEqual(result[0]["name"], "Зарядка")


class TestTracker(unittest.TestCase):
    def test_from_list(self):
        self.assertEqual(len(HabitTracker.from_habits_list(SAMPLE)), 2)

    def test_magic_methods(self):
        tracker = HabitTracker(SAMPLE)
        self.assertIn("2", str(tracker))
        self.assertEqual(len(list(tracker)), 2)
        self.assertEqual(len(tracker), 2)

    def test_from_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "habits.json"
            path.write_text(json.dumps(SAMPLE), encoding="utf-8")
            self.assertEqual(len(HabitTracker.from_json(path)), 2)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            HabitTracker.from_json("no_such_habits_file.json")

    def test_empty_tracker(self):
        self.assertEqual(HabitTracker([]).longest_streak(), 0)

    def test_zero_goal(self):
        habit = {"name":"Тест","dates":[],"goal_per_week":0}
        self.assertEqual(HabitTracker([habit]).completion_percent(habit), 0.0)

    def test_category_method(self):
        tracker = HabitTracker(SAMPLE)
        self.assertEqual(len(tracker.by_category("учёба")), 1)


class TestPipeline(unittest.TestCase):
    def test_process_sorting(self):
        result = HabitPipeline([]).process(SAMPLE)
        self.assertEqual(result[0]["name"], "Зарядка")

    def test_pipeline_len_and_iter(self):
        filters = [create_category_filter("учёба")]
        pipeline = HabitPipeline(filters)
        self.assertEqual(len(pipeline), 1)
        self.assertEqual(list(pipeline), filters)

    def test_combined_filters(self):
        pipeline = HabitPipeline([
            create_category_filter("здоровье"),
            create_streak_filter(2)
        ])
        self.assertEqual(len(pipeline.process(SAMPLE)), 1)


if __name__ == "__main__":
    unittest.main()
