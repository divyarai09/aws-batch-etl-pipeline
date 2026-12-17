import duckdb
from src import config
QUERIES = {
 "Avg max temperature by city": '''SELECT c.city_name, ROUND(AVG(f.temp_max),1) avg_max_c
   FROM fact_weather_daily f JOIN dim_city c USING(city_id) GROUP BY 1 ORDER BY 2 DESC''',
 "Rainiest city": '''SELECT c.city_name, ROUND(SUM(f.precipitation_mm),1) total_rain_mm
   FROM fact_weather_daily f JOIN dim_city c USING(city_id) GROUP BY 1 ORDER BY 2 DESC LIMIT 1''',
 "Weekend vs weekday avg temp": '''SELECT d.is_weekend, ROUND(AVG(f.temp_max),1) avg_max_c
   FROM fact_weather_daily f JOIN dim_date d USING(date_id) GROUP BY 1''',
}
if __name__ == "__main__":
    con = duckdb.connect(config.DB_PATH, read_only=True)
    for title, q in QUERIES.items():
        print(f"\n== {title} =="); print(con.execute(q).df().to_string(index=False))
