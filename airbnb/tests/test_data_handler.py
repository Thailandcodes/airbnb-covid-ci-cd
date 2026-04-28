import pytest
import pandas as pd
from data_handler import load_data, summarize_data, filter_by_price, export_to_json


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "id": [1, 2],
        "name": ["A", "B"],
        "price": [100, 300],
        "neighbourhood": ["X", "Y"],
        "room_type": ["Entire", "Private"]
    })


def test_load_data():
    df = load_data()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_summarize_data():
    df = load_data()
    summary = summarize_data(df)
    assert "price" in summary


def test_filter_price_valid(sample_df):
    filtered = filter_by_price(sample_df, 50, 200)
    assert len(filtered) == 1


def test_filter_price_empty(sample_df):
    filtered = filter_by_price(sample_df, 400, 500)
    assert filtered.empty


def test_export_json(tmp_path, sample_df):
    file = tmp_path / "test.json"
    export_to_json(sample_df, file)
    assert file.exists()

def test_filter_price_includes_boundary_values(sample_df):
    filtered = filter_by_price(sample_df, 100, 300)
    assert len(filtered) == 2


def test_export_json_returns_filename(tmp_path, sample_df):
    file = tmp_path / "airbnb.json"
    result = export_to_json(sample_df, file)
    assert result == file