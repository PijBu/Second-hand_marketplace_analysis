import glob
import duckdb
import pandas as pd

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect("data/marketplace.duckdb")
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

#Top category analysis
quary_0 = open("sql/1.1_top_cat_analysis.sql").read()
top_cat_analysis = conn.execute(quary_0).df()
print("Top category price analysis")
print(top_cat_analysis.to_string(),"\n")

#Mid category analysis
quary_1 = open("sql/1.2_mid_cat_analysis.sql").read()
mid_cat_analysis = conn.execute(quary_1).df()
print("Mid category price analysis")
print(mid_cat_analysis.to_string())

