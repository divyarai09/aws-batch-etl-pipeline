import os
CITIES = {
    "Hyderabad": (17.385, 78.4867), "Mumbai": (19.076, 72.8777),
    "Delhi": (28.6139, 77.209), "Bengaluru": (12.9716, 77.5946), "Chennai": (13.0827, 80.2707),
}
PAST_DAYS = int(os.getenv("PAST_DAYS", 30))
STORAGE = os.getenv("STORAGE", "local")   # local | s3
S3_BUCKET = os.getenv("S3_BUCKET", "")
DATA_DIR = os.getenv("DATA_DIR", "data")
DB_PATH = os.getenv("DB_PATH", "warehouse.duckdb")
