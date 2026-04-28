import typer
from data_handler import load_data, summarize_data, filter_by_date, weekly_report as create_weekly_report

app = typer.Typer()


@app.command()
def summary():
    df = load_data()
    typer.echo(summarize_data(df))


@app.command()
def filter_date(start_date: str, end_date: str):
    df = load_data()
    filtered = filter_by_date(df, start_date, end_date)
    typer.echo(filtered.to_string(index=False))


@app.command()
def weekly_report():
    df = load_data()
    weekly = create_weekly_report(df)
    typer.echo(weekly)


if __name__ == "__main__":
    app()