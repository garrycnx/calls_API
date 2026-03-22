from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Load your CSV
df = pd.read_csv("bank_call_volume_3_years.csv")

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# Home route
@app.get("/")
def home():
    return {"message": "Bank Call Volume API is running"}

# Get all data
@app.get("/data")
def get_data():
    return df.to_dict(orient="records")

# Get data by date
@app.get("/data/{date}")
def get_data_by_date(date: str):
    result = df[df['date'] == date]
    return result.to_dict(orient="records")

# Get last N days data
@app.get("/last/{days}")
def get_last_days(days: int):
    return df.tail(days).to_dict(orient="records")