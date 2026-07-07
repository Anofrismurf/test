"""Решения: python/exercises/03_etl_patterns.py"""

import functools
import time
from typing import Any, Callable, Iterable, Iterator


def batch(iterable: Iterable[Any], batch_size: int) -> Iterator[list]:
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    current: list = []
    for item in iterable:
        current.append(item)
        if len(current) == batch_size:
            yield current
            current = []
    if current:
        yield current


def retry(
    max_attempts: int = 3,
    backoff_seconds: float = 1.0,
    exceptions: tuple = (Exception,),
    sleep_func: Callable[[float], None] = time.sleep,
):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while True:
                attempt += 1
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt >= max_attempts:
                        raise
                    delay = backoff_seconds * (2 ** (attempt - 1))
                    sleep_func(delay)

        return wrapper

    return decorator


def dedupe_by_key(
    records: list[dict],
    key_func: Callable[[dict], Any],
    keep: str = "last",
) -> list[dict]:
    if keep not in ("first", "last"):
        raise ValueError("keep must be 'first' or 'last'")

    order: list[Any] = []
    latest: dict[Any, dict] = {}

    for record in records:
        key = key_func(record)
        if key not in latest:
            order.append(key)
            latest[key] = record
        elif keep == "last":
            latest[key] = record
        # keep == "first" -> оставляем то, что уже сохранено

    return [latest[key] for key in order]


def validate_row(
    row: dict,
    required_fields: list[str],
    numeric_fields: list[str] | None = None,
) -> tuple[bool, list[str]]:
    errors: list[str] = []

    for field in required_fields:
        if field not in row or row[field] is None:
            errors.append(f"missing required field '{field}'")

    for field in numeric_fields or []:
        if field in row and row[field] is not None:
            value = row[field]
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                errors.append(
                    f"field '{field}' must be numeric, got {type(value).__name__}"
                )

    return (len(errors) == 0, errors)
