def run_checks(tables):
    f = tables["fact_weather_daily"]
    errors = []
    if f[["city_id", "date_id"]].isnull().any().any(): errors.append("Null keys in fact table")
    if f.duplicated(["city_id", "date_id"]).any(): errors.append("Duplicate (city, date) rows")
    if not f["temp_max"].between(-50, 60).all(): errors.append("temp_max out of range")
    if (f["temp_max"] < f["temp_min"]).any(): errors.append("temp_max < temp_min")
    if errors: raise ValueError("Data quality failed: " + "; ".join(errors))
    return True
