import glob
import duckdb
import pandas as pd

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect("data/marketplace.duckdb")
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

