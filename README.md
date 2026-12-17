# 🌦️ Batch Weather ETL Pipeline

An end-to-end **batch ETL pipeline** that extracts daily weather data for major Indian cities from the free [Open-Meteo API](https://open-meteo.com/), stores raw data in a **data lake** (local folder or **AWS S3**), transforms it into a **star schema**, and loads it into a **DuckDB** warehouse for analytics.

## 🏗️ Architecture
```
Open-Meteo API ──► Extract (Python) ──► Raw zone (JSON, local / S3)
                                              │
                                              ▼
                                   Transform (pandas) ──► Processed zone (Parquet)
                                              │
                                              ▼
                                   Load ──► DuckDB warehouse (star schema)
                                              │
                                              ▼
                                      SQL analytics queries
```

## 🧰 Tech Stack
Python · pandas · Parquet · DuckDB · SQL · boto3 (S3) · pytest · GitHub Actions

## ⭐ Data Model (Star Schema)
- **fact_weather_daily**: city_id, date_id, temp_max, temp_min, precipitation_mm, wind_max_kmh
- **dim_city**: city_id, city_name, latitude, longitude
- **dim_date**: date_id, date, year, month, day, day_of_week, is_weekend

## 🚀 Run it locally
```bash
git clone https://github.com/divyarai09/aws-batch-etl-pipeline.git
cd aws-batch-etl-pipeline
pip install -r requirements.txt
python -m src.pipeline          # runs extract → transform → load
python -m src.analytics         # sample analytics queries
pytest                          # data quality tests
```
Optional S3: set `STORAGE=s3` and `S3_BUCKET=<your-bucket>` (with AWS credentials configured).

## ✅ Data Quality Checks
No null keys · temperature in valid range · temp_max ≥ temp_min · no duplicate (city, date) rows.

## 📊 Sample Output
_Add a screenshot of `python -m src.analytics` output here._

## 🔮 What I'd improve
- Orchestrate with Airflow (see Project 2)
- Run transforms on AWS Glue and load to Redshift
- Incremental loads and backfills
