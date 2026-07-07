"""Решения: python/exercises/04_generators_iterators.py"""

import time
from collections import deque
from contextlib import contextmanager
from typing import Callable, Iterable, Iterator


def read_lines_stream(lines: Iterable[str]) -> Iterator[str]:
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            continue
        yield line


def pipeline(source: Iterable, *funcs: Callable[[Iterable], Iterable]) -> Iterator:
    stage = source
    for func in funcs:
        stage = func(stage)
    yield from stage


class Paginator:
    def __init__(self, fetch_page: Callable[[int], list]):
        self.fetch_page = fetch_page
        self._page_number = 1
        self._buffer: list = []
        self._exhausted = False

    def __iter__(self):
        return self

    def __next__(self):
        while not self._buffer and not self._exhausted:
            page = self.fetch_page(self._page_number)
            self._page_number += 1
            if not page:
                self._exhausted = True
            else:
                self._buffer = list(page)

        if not self._buffer:
            raise StopIteration

        return self._buffer.pop(0)


def sliding_window(iterable: Iterable, size: int) -> Iterator[tuple]:
    if size <= 0:
        raise ValueError("size must be positive")

    window: deque = deque(maxlen=size)
    for item in iterable:
        window.append(item)
        if len(window) == size:
            yield tuple(window)


@contextmanager
def timer(label: str, on_finish: Callable[[str, float], None] = print):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        on_finish(label, elapsed)
