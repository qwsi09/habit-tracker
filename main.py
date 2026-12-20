import argparse
import logging
import sys
from pathlib import Path

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from habit_tracker import HabitTracker, HabitPipeline
from habit_tracker.factories import (
    create_streak_filter, create_frequency_filter,
    create_category_filter, create_pipeline
)
from habit_tracker.logger import setup_logging


def build_parser():
    parser = argparse.ArgumentParser(description="Простой трекер привычек")
    parser.add_argument("-i", "--input", required=True, help="Входной JSON-файл")
    parser.add_argument("-o", "--output", required=True, help="Файл для результата")
    parser.add_argument("-m", "--mode", required=True,
                        choices=["process", "analyze", "stats"],
                        help="Режим работы")
    parser.add_argument("--min-streak", type=int, default=0,
                        help="Минимальная текущая серия дней")
    parser.add_argument("--min-frequency", type=int, default=0,
                        help="Минимум выполнений за последние 7 дней")
    parser.add_argument("--category", help="Категория привычки")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Подробное логирование")
    return parser


def main():
    args = build_parser().parse_args()
    setup_logging(args.verbose)
    logger = logging.getLogger(__name__)

    try:
        tracker = HabitTracker.from_json(args.input)

        if args.mode == "process":
            filters = []
            if args.min_streak:
                filters.append(create_streak_filter(args.min_streak))
            if args.min_frequency:
                filters.append(create_frequency_filter(args.min_frequency))
            if args.category:
                filters.append(create_category_filter(args.category))
            pipeline = HabitPipeline(filters)
            result = pipeline.process(tracker.habits)
            HabitTracker.from_habits_list(result).to_json(args.output)
            logger.info("Сохранено привычек: %s", len(result))

        elif args.mode == "analyze":
            if args.category:
                result = tracker.by_category(args.category)
            elif args.min_streak:
                result = create_streak_filter(args.min_streak)(tracker.habits)
            else:
                result = tracker.habits
            print(tracker.describe_habits(result))

        elif args.mode == "stats":
            print(tracker.statistics())

        return 0
    except FileNotFoundError:
        logger.error("Входной файл не найден: %s", args.input)
        return 2
    except (ValueError, json.JSONDecodeError) as error:
        logger.error("Ошибка данных: %s", error)
        return 3
    except OSError as error:
        logger.error("Ошибка работы с файлом: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
