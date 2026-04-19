import pytest
from src.main import DataPipeline

@pytest.fixture
def data_pipeline():
    return DataPipeline()

def test_ingest_data(data_pipeline):
    data = data_pipeline.ingest_data("Test Source")
    assert isinstance(data, list)
    assert len(data) > 0
    assert isinstance(data[0], dict)

def test_transform_data(data_pipeline):
    raw_data = [{"id": 1, "value": 5}, {"id": 2, "value": 10}]
    transformed_data = data_pipeline.transform_data(raw_data)
    assert isinstance(transformed_data, list)
    assert len(transformed_data) > 0
    assert transformed_data[0]['value'] == 10  # Check value * 2

def test_load_data(data_pipeline):
    transformed_data = [{"id": 1, "value": 10}, {"id": 2, "value": 20}]
    result = data_pipeline.load_data(transformed_data)
    assert result == True

def test_run_pipeline_success(data_pipeline):
    result = data_pipeline.run_pipeline("Test Source")
    assert result == True
