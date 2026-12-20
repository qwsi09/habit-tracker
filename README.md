# Трекер привычек

Простой консольный проект на Python для хранения привычек в JSON-файле.
Можно отфильтровать привычки по категории, текущей серии дней (сегодня или со вчера) и количеству
выполнений за последние 7 дней, а также посмотреть небольшую статистику.

## Что хранится

Каждая привычка — словарь со следующими полями:

- `name` — название;
- `category` — категория;
- `goal_per_week` — цель выполнений за неделю;
- `dates` — список дат, когда привычка была выполнена (`ГГГГ-ММ-ДД`).

Пример `data/habits.json`:

```json
[
  {
    "name": "Зарядка",
    "category": "здоровье",
    "goal_per_week": 5,
    "dates": ["2026-12-14", "2026-12-15", "2026-12-16"]
  }
]
```

## Структура проекта

```text
habit-tracker/
├── main.py
├── README.md
├── REPORT.md
├── requirements.txt
├── data/
│   └── habits.json
├── src/
│   └── habit_tracker/
│       ├── __init__.py
│       ├── tracker.py
│       ├── factories.py
│       ├── decorators.py
│       ├── pipeline.py
│       └── logger.py
└── tests/
    ├── __init__.py
    └── test_project.py
```

## Запуск

Нужен Python 3.10 или новее. Внешние библиотеки для самой программы не нужны.

```bash
python main.py -i data/habits.json -o data/result.json --mode process --category здоровье
python main.py -i data/habits.json -o data/result.json --mode process --min-streak 2
python main.py -i data/habits.json -o data/result.json --mode process --min-frequency 2
python main.py -i data/habits.json -o data/result.json --mode analyze --category здоровье
python main.py -i data/habits.json -o data/result.json --mode stats
python main.py -i data/habits.json -o data/result.json --mode stats --verbose
```

`process` сохраняет отфильтрованный список в файл `--output`.
`analyze` показывает привычки по категории или минимальной серии.
`stats` показывает общую статистику.

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | обязательный входной JSON |
| `-o`, `--output` | обязательный файл результата |
| `-m`, `--mode` | `process`, `analyze` или `stats` |
| `--min-streak` | минимальная серия дней |
| `--min-frequency` | минимум выполнений за последние 7 дней |
| `--category` | категория привычки |
| `-v`, `--verbose` | подробное логирование |
| `-h`, `--help` | справка |

## Тесты

```bash
python -m unittest discover tests -v
```

Покрытие кода:

```bash
python -m pip install coverage
coverage run --source=habit_tracker -m unittest discover tests
coverage report -m
```

## Профилирование

```bash
python -m cProfile -s cumulative main.py -i data/habits.json -o data/result.json --mode process
python -m timeit -s "import sys; sys.path.insert(0, 'src'); from habit_tracker.factories import create_category_filter; data=[{'category':'здоровье'}]*100" "create_category_filter('здоровье')(data)"
```

## Автор

Автор: [Билас Злата]  
Группа: [ИТ-4]  
GitHub: [https://github.com/qwsi09/habit-tracker.git]
