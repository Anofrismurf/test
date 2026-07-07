import inspect

from _target import load

gi = load("04_generators_iterators")


def test_read_lines_stream_strips_and_skips():
    result = list(gi.read_lines_stream(["  a  ", "", "# comment", "b", "   "]))
    assert result == ["a", "b"]


def test_read_lines_stream_is_lazy_generator():
    assert inspect.isgenerator(gi.read_lines_stream([]))


def test_pipeline_chains_steps():
    to_int = lambda it: (int(x) for x in it)
    only_even = lambda it: (x for x in it if x % 2 == 0)
    squared = lambda it: (x * x for x in it)

    result = list(gi.pipeline(["1", "2", "3", "4"], to_int, only_even, squared))
    assert result == [4, 16]


def test_pipeline_no_funcs_returns_source_items():
    assert list(gi.pipeline([1, 2, 3])) == [1, 2, 3]


def test_paginator_iterates_flat_records():
    pages = {1: ["a", "b"], 2: ["c"], 3: []}
    result = list(gi.Paginator(fetch_page=lambda page_number: pages[page_number]))
    assert result == ["a", "b", "c"]


def test_paginator_empty_first_page():
    pages = {1: []}
    result = list(gi.Paginator(fetch_page=lambda page_number: pages[page_number]))
    assert result == []


def test_paginator_does_not_fetch_beyond_empty_page():
    calls = []

    def fetch_page(page_number):
        calls.append(page_number)
        data = {1: ["a"], 2: []}
        return data[page_number]

    result = list(gi.Paginator(fetch_page=fetch_page))
    assert result == ["a"]
    assert calls == [1, 2]


def test_sliding_window_basic():
    assert list(gi.sliding_window([1, 2, 3, 4, 5], 3)) == [
        (1, 2, 3),
        (2, 3, 4),
        (3, 4, 5),
    ]


def test_sliding_window_too_short():
    assert list(gi.sliding_window([1, 2], 3)) == []


def test_timer_calls_on_finish_with_label():
    events = []

    with gi.timer("step", on_finish=lambda label, elapsed: events.append((label, elapsed))):
        pass

    assert len(events) == 1
    label, elapsed = events[0]
    assert label == "step"
    assert elapsed >= 0


def test_timer_calls_on_finish_even_on_exception():
    events = []
    try:
        with gi.timer("step", on_finish=lambda label, elapsed: events.append(label)):
            raise ValueError("boom")
    except ValueError:
        pass

    assert events == ["step"]
