import pytest
from src.transform import to_dataframe, build_star_schema
from src.quality import run_checks

SAMPLE = [{"city": "Hyderabad", "latitude": 17.38, "longitude": 78.48,
  "daily": {"time": ["2026-12-01", "2026-12-02"], "temperature_2m_max": [29.1, 30.2],
            "temperature_2m_min": [17.0, 18.1], "precipitation_sum": [0.0, 1.2],
            "wind_speed_10m_max": [12.0, 10.5]}}]

def test_star_schema_shapes():
    t = build_star_schema(to_dataframe(SAMPLE))
    assert len(t["dim_city"]) == 1 and len(t["dim_date"]) == 2 and len(t["fact_weather_daily"]) == 2

def test_quality_passes():
    assert run_checks(build_star_schema(to_dataframe(SAMPLE)))

def test_quality_catches_bad_temps():
    t = build_star_schema(to_dataframe(SAMPLE))
    t["fact_weather_daily"].loc[0, "temp_max"] = 5.0
    with pytest.raises(ValueError):
        run_checks(t)
