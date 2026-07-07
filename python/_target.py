"""
Хелпер для тестов: позволяет прогонять один и тот же набор тестов либо на
эталонных решениях (`solutions/`), либо на собственных ответах (`exercises/`)
без дублирования тестового кода.

Использование в тестах:

    from _target import load
    ds = load("01_data_structures")
    ds.two_sum(...)

По умолчанию используется пакет `solutions`. Чтобы протестировать свой код в
`exercises/`, запусти pytest с переменной окружения:

    PREP_TARGET=exercises pytest -q
"""

import importlib
import os

TARGET_PACKAGE = os.environ.get("PREP_TARGET", "solutions")


def load(module_basename: str):
    """Импортирует модуль <TARGET_PACKAGE>.<module_basename> и возвращает его."""
    return importlib.import_module(f"{TARGET_PACKAGE}.{module_basename}")
