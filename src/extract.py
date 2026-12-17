import json, os, datetime as dt, logging, requests
from src import config
log = logging.getLogger(__name__)
URL = "https://api.open-meteo.com/v1/forecast"

def fetch_city(name, lat, lon):
    params = {"latitude": lat, "longitude": lon, "past_days": config.PAST_DAYS, "forecast_days": 1,
              "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
              "timezone": "Asia/Kolkata"}
    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()
    data = r.json(); data["city"] = name
    return data

def save_raw(payload, name):
    run_date = dt.date.today().isoformat()
    key = f"raw/run_date={run_date}/{name.lower()}.json"
    body = json.dumps(payload)
    if config.STORAGE == "s3":
        import boto3
        boto3.client("s3").put_object(Bucket=config.S3_BUCKET, Key=key, Body=body)
    else:
        path = os.path.join(config.DATA_DIR, key)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(body)
    return key

def extract():
    payloads = []
    for name, (lat, lon) in config.CITIES.items():
        p = fetch_city(name, lat, lon); save_raw(p, name); payloads.append(p)
        log.info("Extracted %s", name)
    return payloads
