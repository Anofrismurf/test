import pytest

from _target import load

etl = load("03_etl_patterns")


def test_batch_exact_multiple():
    assert list(etl.batch(range(6), 3)) == [[0, 1, 2], [3, 4, 5]]


def test_batch_with_remainder():
    assert list(etl.batch(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]


def test_batch_empty_iterable():
    assert list(etl.batch([], 3)) == []


def test_batch_invalid_size():
    with pytest.raises(ValueError):
        list(etl.batch([1, 2, 3], 0))


def test_retry_succeeds_after_failures():
    calls = []

    @etl.retry(max_attempts=3, backoff_seconds=0, sleep_func=lambda s: None)
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ValueError("boom")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_retry_raises_after_max_attempts():
    calls = []

    @etl.retry(max_attempts=2, backoff_seconds=0, sleep_func=lambda s: None)
    def always_fails():
        calls.append(1)
        raise ValueError("boom")

    with pytest.raises(ValueError):
        always_fails()
    assert len(calls) == 2


def test_retry_uses_sleep_func_with_backoff():
    sleep_calls = []

    @etl.retry(
        max_attempts=3,
        backoff_seconds=1,
        sleep_func=lambda s: sleep_calls.append(s),
    )
    def always_fails():
        raise ValueError("boom")

    with pytest.raises(ValueError):
        always_fails()
    assert sleep_calls == [1, 2]


def test_retry_does_not_catch_other_exceptions():
    @etl.retry(max_attempts=3, backoff_seconds=0, exceptions=(ValueError,), sleep_func=lambda s: None)
    def raises_type_error():
        raise TypeError("nope")

    with pytest.raises(TypeError):
        raises_type_error()


def test_dedupe_by_key_keep_last():
    records = [
        {"id": 1, "value": "a"},
        {"id": 2, "value": "x"},
        {"id": 1, "value": "b"},
    ]
    result = etl.dedupe_by_key(records, key_func=lambda r: r["id"], keep="last")
    assert result == [{"id": 1, "value": "b"}, {"id": 2, "value": "x"}]


def test_dedupe_by_key_keep_first():
    records = [
        {"id": 1, "value": "a"},
        {"id": 2, "value": "x"},
        {"id": 1, "value": "b"},
    ]
    result = etl.dedupe_by_key(records, key_func=lambda r: r["id"], keep="first")
    assert result == [{"id": 1, "value": "a"}, {"id": 2, "value": "x"}]


def test_validate_row_missing_field():
    is_valid, errors = etl.validate_row({"id": 1}, ["id", "amount"])
    assert is_valid is False
    assert "missing required field 'amount'" in errors


def test_validate_row_non_numeric_field():
    is_valid, errors = etl.validate_row(
        {"id": 1, "amount": "not a number"}, ["id", "amount"], ["amount"]
    )
    assert is_valid is False
    assert errors == ["field 'amount' must be numeric, got str"]


def test_validate_row_valid():
    is_valid, errors = etl.validate_row(
        {"id": 1, "amount": 10.5}, ["id", "amount"], ["amount"]
    )
    assert is_valid is True
    assert errors == []
