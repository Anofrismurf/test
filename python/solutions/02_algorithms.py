"""Решения: python/exercises/02_algorithms.py"""

import heapq
from typing import Iterable, Iterator


def binary_search(sorted_list: list[int], target: int) -> int:
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def merge_sorted_iterables(*iterables: Iterable[int]) -> Iterator[int]:
    # heapq.merge — это готовая ленивая k-way merge реализация: держит в куче
    # по одному "текущему" элементу от каждого источника, каждый next() —
    # O(log k). Ровно та же идея, что лежит в основе external merge sort.
    yield from heapq.merge(*iterables)


def top_k_frequent(items: list, k: int) -> list:
    counts: dict = {}
    first_seen: dict = {}
    for idx, item in enumerate(items):
        counts[item] = counts.get(item, 0) + 1
        if item not in first_seen:
            first_seen[item] = idx

    unique_items = sorted(
        counts.keys(),
        key=lambda item: (-counts[item], first_seen[item]),
    )
    return unique_items[:k]


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []

    sorted_intervals = sorted(intervals, key=lambda pair: pair[0])
    merged = [sorted_intervals[0]]

    for start, end in sorted_intervals[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))

    return merged


def find_missing_ids(ids: list[int]) -> list[int]:
    if not ids:
        return []
    existing = set(ids)
    return [i for i in range(min(ids), max(ids) + 1) if i not in existing]
