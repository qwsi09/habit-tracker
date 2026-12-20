"""Простые декораторы для функций проекта."""
import functools
import logging
import time

logger = logging.getLogger(__name__)


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов функции %s", func.__name__)
        return func(*args, **kwargs)
    return wrapper


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Новый декоратор: записывает время выполнения функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        logger.debug("%s выполнена за %.6f сек.",
                     func.__name__, time.perf_counter() - start)
        return result
    return wrapper
