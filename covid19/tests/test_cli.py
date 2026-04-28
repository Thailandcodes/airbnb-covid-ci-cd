from typer.testing import CliRunner
from cli import app

runner = CliRunner()


def test_summary_command():
    result = runner.invoke(app, ["summary"])
    assert result.exit_code == 0


def test_filter_date_command():
    result = runner.invoke(app, ["filter-date", "2023-01-01", "2023-01-15"])
    assert result.exit_code == 0


def test_weekly_report_command():
    result = runner.invoke(app, ["weekly-report"])
    assert result.exit_code == 0