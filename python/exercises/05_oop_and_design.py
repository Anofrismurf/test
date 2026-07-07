"""
Задачи: ООП-абстракции пайплайна (Extractor / Transformer / Loader) и
иерархия исключений — то, как на практике структурируют ETL-код так, чтобы
его было легко тестировать и расширять.
"""

from abc import ABC, abstractmethod
from typing import Any


class RetryableError(Exception):
    """Временная ошибка (например, сетевой таймаут) — операцию стоит повторить."""


class NonRetryableError(Exception):
    """Ошибка, повтор которой не поможет (например, битые данные)."""


class DataQualityError(NonRetryableError):
    """Данные не прошли проверку качества (data quality check)."""


class Extractor(ABC):
    """Источник данных для пайплайна."""

    @abstractmethod
    def extract(self) -> list[dict]:
        """Верни список "сырых" записей."""
        raise NotImplementedError


class Transformer(ABC):
    """Шаг трансформации данных."""

    @abstractmethod
    def transform(self, records: list[dict]) -> list[dict]:
        """Примени трансформацию и верни новый список записей."""
        raise NotImplementedError


class Loader(ABC):
    """Приёмник данных для пайплайна."""

    @abstractmethod
    def load(self, records: list[dict]) -> int:
        """Загрузи записи в целевое хранилище, верни количество загруженных."""
        raise NotImplementedError


class InMemoryExtractor(Extractor):
    """Extractor для тестов: просто возвращает заранее заданные записи."""

    def __init__(self, records: list[dict]):
        self._records = records

    def extract(self) -> list[dict]:
        return list(self._records)


class FilterTransformer(Transformer):
    """Transformer, оставляющий только записи, удовлетворяющие predicate."""

    def __init__(self, predicate):
        self._predicate = predicate

    def transform(self, records: list[dict]) -> list[dict]:
        raise NotImplementedError


class InMemoryLoader(Loader):
    """Loader для тестов: сохраняет загруженные записи в self.loaded."""

    def __init__(self):
        self.loaded: list[dict] = []

    def load(self, records: list[dict]) -> int:
        raise NotImplementedError


class Pipeline:
    """
    Оркестратор: extract -> последовательные transform -> load.

    Реализуй метод run():
    1. Получи "сырые" записи через self.extractor.extract().
    2. Прогони их последовательно через все self.transformers
       (выход одного transformer — вход следующего).
    3. Загрузи финальный список записей через self.loader.load(...).
    4. Верни словарь {"extracted": N, "loaded": M}, где N — количество
       записей после extract, M — количество записей, которые вернул
       loader.load(...).

    Любое исключение из extract/transform/load должно "пробрасываться" наверх
    без подавления (пайплайн не должен молча проглатывать ошибки).
    """

    def __init__(
        self,
        extractor: Extractor,
        transformers: list[Transformer],
        loader: Loader,
    ):
        self.extractor = extractor
        self.transformers = transformers
        self.loader = loader

    def run(self) -> dict[str, Any]:
        raise NotImplementedError
