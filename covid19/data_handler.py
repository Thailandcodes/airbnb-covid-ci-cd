import pandas as pd


def load_data(filename="covid_data.csv"):
    return pd.read_csv(filename)


def summarize_data(df):
    return df.describe(include="all")


def filter_by_date(df, start_date, end_date):
    return df[(df["date"] >= start_date) & (df["date"] <= end_date)]


def weekly_report(df):
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    weekly = df.resample("W", on="date")[["cases", "deaths"]].sum()
    return weekly