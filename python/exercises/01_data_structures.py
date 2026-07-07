"""
Задачи: базовые структуры данных (списки, словари, множества).

Реализуй каждую функцию вместо `raise NotImplementedError(...)`.
"""

from typing import Any


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """
    Найди индексы двух чисел в nums, сумма которых равна target.
    Верни кортеж (i, j), i < j. Если решения нет — верни None.
    Требуемая сложность: O(n) по времени (используй словарь value -> index).

    >>> two_sum([2, 7, 11, 15], 9)
    (0, 1)
    """
    raise NotImplementedError


def group_by(records: list[dict], key: str) -> dict[Any, list[dict]]:
    """
    Сгруппируй список словарей по значению поля `key`.
    Порядок записей внутри каждой группы должен совпадать с порядком в исходном
    списке.

    >>> group_by([{"city": "Москва", "id": 1}, {"city": "Казань", "id": 2},
    ...           {"city": "Москва", "id": 3}], "city")
    {'Москва': [{'city': 'Москва', 'id': 1}, {'city': 'Москва', 'id': 3}],
     'Казань': [{'city': 'Казань', 'id': 2}]}
    """
    raise NotImplementedError


def most_frequent_element(items: list) -> Any:
    """
    Верни самый часто встречающийся элемент списка.
    При равной частоте — верни тот, что встретился раньше в исходном списке.
    Список гарантированно не пуст.

    >>> most_frequent_element([1, 2, 2, 3, 1, 2])
    2
    """
    raise NotImplementedError


def flatten(nested: list) -> list:
    """
    "Расплющи" произвольно вложенный список в плоский список (без вложенных
    списков внутри), сохраняя порядок элементов.

    >>> flatten([1, [2, [3, 4], 5], [6]])
    [1, 2, 3, 4, 5, 6]
    """
    raise NotImplementedError


def dedupe_preserve_order(items: list) -> list:
    """
    Убери дубликаты из списка, сохранив порядок ПЕРВОГО появления каждого
    элемента.

    >>> dedupe_preserve_order([3, 1, 3, 2, 1, 4])
    [3, 1, 2, 4]
    """
    raise NotImplementedError
