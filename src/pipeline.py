import logging
from src.extract import extract
from src.transform import to_dataframe, build_star_schema, save_processed
from src.quality import run_checks
from src.load import load
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def run():
    payloads = extract()
    tables = build_star_schema(to_dataframe(payloads))
    run_checks(tables)
    save_processed(tables)
    load(tables)
    logging.info("Pipeline complete: %d fact rows", len(tables["fact_weather_daily"]))

if __name__ == "__main__":
    run()
