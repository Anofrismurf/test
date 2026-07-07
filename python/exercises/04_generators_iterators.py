"""
Задачи: генераторы, ленивые конвейеры, кастомные итераторы, context manager.
"""

import time
from contextlib import contextmanager
from typing import Callable, Iterable, Iterator


def read_lines_stream(lines: Iterable[str]) -> Iterator[str]:
    """
    Ленивый генератор построчной обработки "файла" (здесь — любой iterable
    строк, в реальности мог бы быть открытый файловый объект):
    - убери начальные/конечные пробелы у каждой строки;
    - пропусти пустые строки;
    - пропусти строки-комментарии (начинающиеся с '#' после strip).

    >>> list(read_lines_stream(["  a  ", "", "# comment", "b"]))
    ['a', 'b']
    """
    raise NotImplementedError


def pipeline(source: Iterable, *funcs: Callable[[Iterable], Iterable]) -> Iterator:
    """
    Собери ленивый конвейер обработки: каждая функция из funcs принимает
    итерируемый объект и возвращает итерируемый объект (обычно генератор),
    результат каждого шага передаётся в следующий. Верни итератор финального
    результата, не материализуя промежуточные шаги в списки.

    >>> to_int = lambda it: (int(x) for x in it)
    >>> only_even = lambda it: (x for x in it if x % 2 == 0)
    >>> squared = lambda it: (x * x for x in it)
    >>> list(pipeline(["1", "2", "3", "4"], to_int, only_even, squared))
    [4, 16]
    """
    raise NotImplementedError


class Paginator:
    """
    Кастомный итератор, эмулирующий постраничную выгрузку данных из внешнего
    API. fetch_page(page_number) — функция, принимающая номер страницы
    (начиная с 1) и возвращающая список записей этой страницы (или пустой
    список, если данных больше нет).

    Итерация должна выдавать ОТДЕЛЬНЫЕ ЗАПИСИ (не страницы целиком), лениво
    дозагружая следующую страницу по необходимости, и останавливаться, когда
    fetch_page возвращает пустой список.

    >>> pages = {1: ["a", "b"], 2: ["c"], 3: []}
    >>> list(Paginator(fetch_page=lambda page_number: pages[page_number]))
    ['a', 'b', 'c']
    """

    def __init__(self, fetch_page: Callable[[int], list]):
        self.fetch_page = fetch_page
        raise NotImplementedError

    def __iter__(self):
        return self

    def __next__(self):
        raise NotImplementedError


def sliding_window(iterable: Iterable, size: int) -> Iterator[tuple]:
    """
    Ленивый генератор скользящего окна фиксированного размера `size` по
    iterable. Если элементов меньше size — генератор ничего не выдаёт.
    Полезно для расчёта скользящих метрик (moving average) по потоку данных
    без материализации всего потока в память.

    >>> list(sliding_window([1, 2, 3, 4, 5], 3))
    [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    """
    raise NotImplementedError


@contextmanager
def timer(label: str, on_finish: Callable[[str, float], None] = print):
    """
    Context manager для замера времени выполнения блока кода — типичная
    вещь для инструментирования шагов ETL-пайплайна (сколько заняла загрузка,
    сколько — трансформация).

    По выходу из блока (в том числе при исключении) должен вызвать
    on_finish(label, elapsed_seconds).

    >>> events = []
    >>> with timer("step", on_finish=lambda label, elapsed: events.append(label)):
    ...     pass
    >>> events
    ['step']
    """
    raise NotImplementedError
