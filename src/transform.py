import pandas as pd
from src import config

def to_dataframe(payloads):
    frames = []
    for p in payloads:
        d = p["daily"]
        frames.append(pd.DataFrame({
            "city_name": p["city"], "latitude": p["latitude"], "longitude": p["longitude"],
            "date": pd.to_datetime(d["time"]).date,
            "temp_max": d["temperature_2m_max"], "temp_min": d["temperature_2m_min"],
            "precipitation_mm": d["precipitation_sum"], "wind_max_kmh": d["wind_speed_10m_max"],
        }))
    df = pd.concat(frames, ignore_index=True)
    return df.dropna(subset=["temp_max", "temp_min"]).drop_duplicates(["city_name", "date"])

def build_star_schema(df):
    dim_city = (df[["city_name", "latitude", "longitude"]].drop_duplicates("city_name")
                .reset_index(drop=True))
    dim_city.insert(0, "city_id", dim_city.index + 1)
    dates = pd.to_datetime(pd.Series(sorted(df["date"].unique())))
    dim_date = pd.DataFrame({"date_id": dates.dt.strftime("%Y%m%d").astype(int), "date": dates.dt.date,
        "year": dates.dt.year, "month": dates.dt.month, "day": dates.dt.day,
        "day_of_week": dates.dt.day_name(), "is_weekend": dates.dt.dayofweek >= 5})
    fact = df.merge(dim_city[["city_id", "city_name"]], on="city_name")
    fact["date_id"] = pd.to_datetime(fact["date"]).dt.strftime("%Y%m%d").astype(int)
    fact = fact[["city_id", "date_id", "temp_max", "temp_min", "precipitation_mm", "wind_max_kmh"]]
    return {"dim_city": dim_city, "dim_date": dim_date, "fact_weather_daily": fact}

def save_processed(tables):
    import os
    out = os.path.join(config.DATA_DIR, "processed"); os.makedirs(out, exist_ok=True)
    for name, t in tables.items():
        t.to_parquet(os.path.join(out, f"{name}.parquet"), index=False)
