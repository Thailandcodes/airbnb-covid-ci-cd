import pandas as pd


def load_data(filename="listings.csv"):
    return pd.read_csv(filename)


def summarize_data(df):
    return df.describe(include="all")


def filter_by_price(df, min_price, max_price):
    return df[(df["price"] >= min_price) & (df["price"] <= max_price)]


def export_to_json(df, filename):
    df.to_json(filename, orient="records", indent=2)
    return filename