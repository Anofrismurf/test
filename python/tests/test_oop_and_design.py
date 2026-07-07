import pytest

from _target import load

design = load("05_oop_and_design")


def test_filter_transformer():
    transformer = design.FilterTransformer(predicate=lambda r: r["amount"] > 0)
    records = [{"amount": 10}, {"amount": -5}, {"amount": 3}]
    assert transformer.transform(records) == [{"amount": 10}, {"amount": 3}]


def test_in_memory_loader_tracks_loaded_records():
    loader = design.InMemoryLoader()
    count = loader.load([{"id": 1}, {"id": 2}])
    assert count == 2
    assert loader.loaded == [{"id": 1}, {"id": 2}]


def test_pipeline_runs_extract_transform_load():
    extractor = design.InMemoryExtractor(
        [{"id": 1, "amount": 10}, {"id": 2, "amount": -5}, {"id": 3, "amount": 3}]
    )
    transformer = design.FilterTransformer(predicate=lambda r: r["amount"] > 0)
    loader = design.InMemoryLoader()

    pipeline = design.Pipeline(extractor, [transformer], loader)
    result = pipeline.run()

    assert result == {"extracted": 3, "loaded": 2}
    assert loader.loaded == [{"id": 1, "amount": 10}, {"id": 3, "amount": 3}]


def test_pipeline_with_multiple_transformers_chains_them():
    extractor = design.InMemoryExtractor(
        [{"id": 1, "amount": 10}, {"id": 2, "amount": 5}, {"id": 3, "amount": 3}]
    )
    keep_gt_4 = design.FilterTransformer(predicate=lambda r: r["amount"] > 4)
    keep_id_not_2 = design.FilterTransformer(predicate=lambda r: r["id"] != 2)
    loader = design.InMemoryLoader()

    pipeline = design.Pipeline(extractor, [keep_gt_4, keep_id_not_2], loader)
    result = pipeline.run()

    assert result == {"extracted": 3, "loaded": 1}
    assert loader.loaded == [{"id": 1, "amount": 10}]


def test_pipeline_propagates_extractor_errors():
    class FailingExtractor(design.Extractor):
        def extract(self):
            raise design.NonRetryableError("source unavailable")

    pipeline = design.Pipeline(FailingExtractor(), [], design.InMemoryLoader())

    with pytest.raises(design.NonRetryableError):
        pipeline.run()


def test_data_quality_error_is_non_retryable():
    assert issubclass(design.DataQualityError, design.NonRetryableError)
    assert not issubclass(design.DataQualityError, design.RetryableError)


def test_extractor_is_abstract():
    with pytest.raises(TypeError):
        design.Extractor()
