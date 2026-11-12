import glob
import duckdb

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect("data/marketplace.duckdb")
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

#Categories table:
conn.execute("""CREATE OR REPLACE TABLE categories_table AS WITH distinct_categories AS (
                              SELECT DISTINCT category_name FROM raw WHERE category_name IS NOT NULL)
                              SELECT 
                              ROW_NUMBER() OVER (ORDER BY category_name)                AS category_id,
                              category_name,
                              SPLIT_PART(category_name, '/', 1)                         AS category_top,
                              SPLIT_PART(category_name, '/', 2)                         AS category_mid,
                              REGEXP_EXTRACT(category_name, '^[^/]+/[^/]+/(.*)$', 1)    AS category_low
                              FROM distinct_categories""")

#Check row number
n_rows = conn.execute("""SELECT COUNT(*) FROM categories_table""").fetchone()[0]
print(f"Number of rows: {n_rows}\n")

#Check unique IDs
n_ids = conn.execute("""SELECT COUNT(DISTINCT category_id) FROM categories_table""").fetchone()[0]
print(f"Number of ids: {n_ids}\n")

#Check if the categories split well
t_cat = conn.execute("""SELECT category_id, category_top, category_mid, category_low FROM categories_table
                     WHERE category_low LIKE '%/%' ORDER BY category_id""").df()
print("Long category split:")
print(t_cat.to_string(index=False),"\n")

#Row print
few_rows = conn.execute("""SELECT * FROM categories_table LIMIT 5""").df()
print(f"A few normal rows:")
print(few_rows.to_string(index=False))

conn.close()