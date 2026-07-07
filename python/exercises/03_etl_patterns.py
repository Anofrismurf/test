"""
Задачи: типичные ETL-паттерны — батчинг, retry с backoff, дедупликация
(compaction по ключу, как в CDC), валидация строк (data quality).
"""

import time
from typing import Any, Callable, Iterable, Iterator


def batch(iterable: Iterable[Any], batch_size: int) -> Iterator[list]:
    """
    Ленивый генератор: разбей iterable на чанки (списки) размером не более
    batch_size. Последний чанк может быть меньше. Не материализуй весь
    iterable в память сразу — работай потоково.

    >>> list(batch(range(7), 3))
    [[0, 1, 2], [3, 4, 5], [6]]
    """
    raise NotImplementedError


def retry(
    max_attempts: int = 3,
    backoff_seconds: float = 1.0,
    exceptions: tuple = (Exception,),
    sleep_func: Callable[[float], None] = time.sleep,
):
    """
    Декоратор-фабрика: возвращает декоратор, который повторяет вызов функции
    при возникновении исключений из `exceptions`, с экспоненциальным backoff
    (1x, 2x, 4x, ... * backoff_seconds между попытками).

    После max_attempts неудачных попыток должно быть выброшено последнее
    пойманное исключение.

    Параметр sleep_func нужен, чтобы в тестах не ждать реальное время —
    вызывай именно его, а не time.sleep напрямую.

    >>> calls = []
    >>> @retry(max_attempts=3, backoff_seconds=0, sleep_func=lambda s: None)
    ... def flaky():
    ...     calls.append(1)
    ...     if len(calls) < 3:
    ...         raise ValueError("boom")
    ...     return "ok"
    >>> flaky()
    'ok'
    >>> len(calls)
    3
    """
    raise NotImplementedError


def dedupe_by_key(
    records: list[dict],
    key_func: Callable[[dict], Any],
    keep: str = "last",
) -> list[dict]:
    """
    Дедуплицируй записи по ключу, возвращаемому key_func.
    keep="last" — оставить последнюю встреченную запись для каждого ключа
    (типичный паттерн для CDC-компакции: последнее изменение "выигрывает").
    keep="first" — оставить первую встреченную запись.

    Порядок результата: порядок первого появления каждого уникального ключа
    в исходном списке (даже если keep="last" — позиция в результате остаётся
    по первому появлению, но содержимое записи — от последнего).

    >>> records = [
    ...     {"id": 1, "value": "a"},
    ...     {"id": 2, "value": "x"},
    ...     {"id": 1, "value": "b"},
    ... ]
    >>> dedupe_by_key(records, key_func=lambda r: r["id"], keep="last")
    [{'id': 1, 'value': 'b'}, {'id': 2, 'value': 'x'}]
    """
    raise NotImplementedError


def validate_row(
    row: dict,
    required_fields: list[str],
    numeric_fields: list[str] | None = None,
) -> tuple[bool, list[str]]:
    """
    Проверь строку данных (data quality check):
    1. Все поля из required_fields должны присутствовать в row и быть не None.
    2. Все поля из numeric_fields (если переданы), если присутствуют,
       должны быть int или float (не строкой, не None).

    Верни (is_valid, errors), где errors — список человекочитаемых сообщений
    об ошибках (пустой список, если всё ок).

    >>> validate_row({"id": 1, "amount": "not a number"}, ["id", "amount"], ["amount"])
    (False, ["field 'amount' must be numeric, got str"])
    >>> validate_row({"id": 1, "amount": 10.5}, ["id", "amount"], ["amount"])
    (True, [])
    """
    raise NotImplementedError
