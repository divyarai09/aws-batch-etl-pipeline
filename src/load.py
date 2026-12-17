import duckdb
from src import config

def load(tables):
    con = duckdb.connect(config.DB_PATH)
    for name, df in tables.items():
        con.register("tmp_df", df)
        con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM tmp_df")
        con.unregister("tmp_df")
    con.close()
