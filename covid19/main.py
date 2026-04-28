from fastapi import FastAPI
from data_handler import load_data, summarize_data, filter_by_date, weekly_report

app = FastAPI(title="COVID-19 API")


@app.get("/")
def home():
    return {"message": "COVID-19 API running"}


@app.get("/covid/")
def get_covid_data():
    df = load_data()
    return df.to_dict(orient="records")


@app.get("/covid/summary/")
def get_summary():
    df = load_data()
    return summarize_data(df).to_dict()


@app.get("/covid/filter/")
def filter_covid_data(start_date: str, end_date: str):
    df = load_data()
    filtered = filter_by_date(df, start_date, end_date)
    return filtered.to_dict(orient="records")


@app.get("/covid/weekly-report/")
def get_weekly_report():
    df = load_data()
    report = weekly_report(df).reset_index()
    report["date"] = report["date"].astype(str)
    return report.to_dict(orient="records")