import pytest
import pandas as pd
from data_handler import load_data, summarize_data, filter_by_date, weekly_report


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "date": ["2023-01-01", "2023-01-10"],
        "country": ["USA", "USA"],
        "cases": [1000, 2000],
        "deaths": [20, 30]
    })


def test_load_data():
    df = load_data()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_summarize_data():
    df = load_data()
    summary = summarize_data(df)
    assert "cases" in summary


def test_filter_date(sample_df):
    filtered = filter_by_date(sample_df, "2023-01-01", "2023-01-05")
    assert len(filtered) == 1


def test_weekly_report(sample_df):
    report = weekly_report(sample_df)
    assert not report.empty

def test_filter_date_empty(sample_df):
    filtered = filter_by_date(sample_df, "2024-01-01", "2024-01-31")
    assert filtered.empty


def test_weekly_report_has_cases_column(sample_df):
    report = weekly_report(sample_df)
    assert "cases" in report.columns


def test_weekly_report_has_deaths_column(sample_df):
    report = weekly_report(sample_df)
    assert "deaths" in report.columns