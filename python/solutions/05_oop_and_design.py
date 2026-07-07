"""Решения: python/exercises/05_oop_and_design.py"""

from abc import ABC, abstractmethod
from typing import Any


class RetryableError(Exception):
    """Временная ошибка (например, сетевой таймаут) — операцию стоит повторить."""


class NonRetryableError(Exception):
    """Ошибка, повтор которой не поможет (например, битые данные)."""


class DataQualityError(NonRetryableError):
    """Данные не прошли проверку качества (data quality check)."""


class Extractor(ABC):
    @abstractmethod
    def extract(self) -> list[dict]:
        raise NotImplementedError


class Transformer(ABC):
    @abstractmethod
    def transform(self, records: list[dict]) -> list[dict]:
        raise NotImplementedError


class Loader(ABC):
    @abstractmethod
    def load(self, records: list[dict]) -> int:
        raise NotImplementedError


class InMemoryExtractor(Extractor):
    def __init__(self, records: list[dict]):
        self._records = records

    def extract(self) -> list[dict]:
        return list(self._records)


class FilterTransformer(Transformer):
    def __init__(self, predicate):
        self._predicate = predicate

    def transform(self, records: list[dict]) -> list[dict]:
        return [record for record in records if self._predicate(record)]


class InMemoryLoader(Loader):
    def __init__(self):
        self.loaded: list[dict] = []

    def load(self, records: list[dict]) -> int:
        self.loaded.extend(records)
        return len(records)


class Pipeline:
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
        records = self.extractor.extract()
        extracted_count = len(records)

        for transformer in self.transformers:
            records = transformer.transform(records)

        loaded_count = self.loader.load(records)

        return {"extracted": extracted_count, "loaded": loaded_count}
