import glob
import duckdb

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect()
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

#Row count
row_count = conn.execute("SELECT COUNT(*) FROM raw").fetchone()[0]
print(f"Row count: {row_count}\n")

#Column summaries
summary = conn.execute("SUMMARIZE raw").df()
print("Summary:")
print(summary[["column_name", "column_type", "approx_unique", "null_percentage", "min", "max"]].to_string(index=False),"\n")

#Categorical data count
print("Value counts for categorical columns:")
for col in ["item_condition_id", "shipping"]:
    counts = conn.execute(f"SELECT '{col}' AS value, COUNT(*) AS n FROM raw GROUP BY 1 ORDER BY n DESC").df()
    print(f"Column name: {col}")
    print(counts.to_string(index=False),"\n")



conn.close()