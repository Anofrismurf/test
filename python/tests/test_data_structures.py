from _target import load

ds = load("01_data_structures")


def test_two_sum_found():
    assert ds.two_sum([2, 7, 11, 15], 9) == (0, 1)


def test_two_sum_not_found():
    assert ds.two_sum([1, 2, 3], 100) is None


def test_two_sum_later_pair():
    assert ds.two_sum([3, 2, 4], 6) == (1, 2)


def test_group_by_preserves_order():
    records = [
        {"city": "Москва", "id": 1},
        {"city": "Казань", "id": 2},
        {"city": "Москва", "id": 3},
    ]
    result = ds.group_by(records, "city")
    assert result == {
        "Москва": [{"city": "Москва", "id": 1}, {"city": "Москва", "id": 3}],
        "Казань": [{"city": "Казань", "id": 2}],
    }


def test_most_frequent_element_simple():
    assert ds.most_frequent_element([1, 2, 2, 3, 1, 2]) == 2


def test_most_frequent_element_tie_breaks_by_first_seen():
    # 'a' и 'b' встречаются по 2 раза, 'a' встретилась раньше
    assert ds.most_frequent_element(["a", "b", "a", "b"]) == "a"


def test_flatten_nested():
    assert ds.flatten([1, [2, [3, 4], 5], [6]]) == [1, 2, 3, 4, 5, 6]


def test_flatten_flat_list_unchanged():
    assert ds.flatten([1, 2, 3]) == [1, 2, 3]


def test_dedupe_preserve_order():
    assert ds.dedupe_preserve_order([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]


def test_dedupe_preserve_order_empty():
    assert ds.dedupe_preserve_order([]) == []
