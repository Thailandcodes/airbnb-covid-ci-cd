import typer
from data_handler import load_data, summarize_data, filter_by_price, export_to_json

app = typer.Typer()


@app.command()
def summary():
    df = load_data()
    typer.echo(summarize_data(df))


@app.command()
def filter_price(min_price: float, max_price: float):
    df = load_data()
    filtered = filter_by_price(df, min_price, max_price)
    typer.echo(filtered.to_string(index=False))


@app.command()
def export_json(filename: str):
    df = load_data()
    export_to_json(df, filename)
    typer.echo(f"Exported to {filename}")


if __name__ == "__main__":
    app()