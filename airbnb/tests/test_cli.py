from typer.testing import CliRunner
from cli import app

runner = CliRunner()


def test_summary_command():
    result = runner.invoke(app, ["summary"])
    assert result.exit_code == 0


def test_filter_price_command():
    result = runner.invoke(app, ["filter-price", "50", "200"])
    assert result.exit_code == 0


def test_export_json_command(tmp_path):
    file = str(tmp_path / "out.json")
    result = runner.invoke(app, ["export-json", file])
    assert result.exit_code == 0