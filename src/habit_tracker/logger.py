"""Настройка логирования в консоль и файл."""
import logging
from pathlib import Path


def setup_logging(verbose=False):
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_path, encoding="utf-8", mode="a")
        ],
        force=True
    )
