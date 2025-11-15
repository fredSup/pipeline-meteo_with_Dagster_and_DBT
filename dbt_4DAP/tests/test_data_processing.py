import pandas as pd
import os

def setup_module(module):
    os.makedirs("data", exist_ok=True)
    df1 = pd.DataFrame({"temperature_moyenne": [21.5, 28.0, 35.6]})
    df1.to_csv("data/mart_weather_daily_sample.csv", index=False)

    df2 = pd.DataFrame({"temperature_moyenne": [10.0, -5.0, 60.0]})
    df2.to_csv("data/mart_weather_daily_sample2.csv", index=False)

def test_temperature_not_null():
    df = pd.read_csv("data/mart_weather_daily_sample.csv")
    assert df["temperature_moyenne"].notnull().all()

def test_temperature_within_range():
    df = pd.read_csv("data/mart_weather_daily_sample2.csv")
    assert ((df["temperature_moyenne"] >= -60) & (df["temperature_moyenne"] <= 60)).all()
