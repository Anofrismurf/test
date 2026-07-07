from _target import load

algo = load("02_algorithms")


def test_binary_search_found():
    assert algo.binary_search([1, 3, 5, 7, 9, 11], 7) == 3


def test_binary_search_not_found():
    assert algo.binary_search([1, 3, 5, 7, 9, 11], 4) == -1


def test_binary_search_empty_list():
    assert algo.binary_search([], 1) == -1


def test_merge_sorted_iterables():
    result = list(algo.merge_sorted_iterables([1, 4, 7], [2, 3, 8], [0, 5]))
    assert result == [0, 1, 2, 3, 4, 5, 7, 8]


def test_merge_sorted_iterables_with_empty_source():
    result = list(algo.merge_sorted_iterables([], [1, 2], []))
    assert result == [1, 2]


def test_top_k_frequent_basic():
    assert algo.top_k_frequent(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]


def test_top_k_frequent_tie_break_by_first_seen():
    # 'x' и 'y' встречаются по 1 разу каждый, 'x' раньше в списке
    assert algo.top_k_frequent(["x", "y"], 1) == ["x"]


def test_merge_intervals():
    assert algo.merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [
        (1, 6),
        (8, 10),
        (15, 18),
    ]


def test_merge_intervals_touching():
    assert algo.merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]


def test_merge_intervals_empty():
    assert algo.merge_intervals([]) == []


def test_find_missing_ids():
    assert algo.find_missing_ids([1, 2, 4, 7, 8]) == [3, 5, 6]


def test_find_missing_ids_no_gaps():
    assert algo.find_missing_ids([5, 6, 7]) == []


def test_find_missing_ids_empty():
    assert algo.find_missing_ids([]) == []
