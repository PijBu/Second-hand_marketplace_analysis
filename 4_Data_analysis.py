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
print(mid_cat_analysis.to_string(),"\n")

#Brand price analysis
quary_2 = open("sql/2.1_brand_analysis.sql").read()
brand_cat_analysis = conn.execute(quary_2).df()
print("Brand category price analysis","\n")
print("Top 10 brands")
print(brand_cat_analysis.head(10).to_string(),"\n")
print("Bottom 10 brands")
print(brand_cat_analysis.tail(10).to_string(),"\n")
print("Unknown brand")
print(brand_cat_analysis[brand_cat_analysis["brand_name"] == "unknown"].to_string(),"\n")
