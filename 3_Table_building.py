import glob
import duckdb

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect("data/marketplace.duckdb")
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

### Categories table ###

conn.execute("""CREATE OR REPLACE TABLE category_table AS WITH distinct_categories AS (
                              SELECT DISTINCT category_name FROM raw WHERE category_name IS NOT NULL)
                              SELECT 
                              ROW_NUMBER() OVER (ORDER BY category_name)                AS category_id,
                              category_name,
                              SPLIT_PART(category_name, '/', 1)                         AS category_top,
                              SPLIT_PART(category_name, '/', 2)                         AS category_mid,
                              REGEXP_EXTRACT(category_name, '^[^/]+/[^/]+/(.*)$', 1)    AS category_low
                              FROM distinct_categories""")

#Check row number
n_rows = conn.execute("""SELECT COUNT(*) FROM category_table""").fetchone()[0]
print(f"Number of 'category_table' rows: {n_rows}\n")

#Check unique IDs
n_ids = conn.execute("""SELECT COUNT(DISTINCT category_id) FROM category_table""").fetchone()[0]
print(f"Number of 'category_table' ids: {n_ids}\n")

#Check if the categories split well
t_cat = conn.execute("""SELECT category_id, category_top, category_mid, category_low FROM category_table
                     WHERE category_low LIKE '%/%' ORDER BY category_id""").df()
print("Long category split in 'category_table':")
print(t_cat.to_string(index=False),"\n")

#The .head()
few_rows = conn.execute("""SELECT * FROM category_table LIMIT 5""").df()
print(f"A few normal rows from 'category_table':")
print(few_rows.to_string(index=False),"\n")





### Brands table ###

#First check if there exists a brand called 'unknown':
n_brand_unk = conn.execute("""SELECT COUNT(*) FROM raw WHERE LOWER(brand_name) = 'unknown' """).fetchone()[0]
print(f"Number of items branded 'unknown' in the original table: {n_brand_unk}\n")

#The table itself
conn.execute("""CREATE OR REPLACE TABLE brand_table AS WITH distinct_brands AS (
                    SELECT DISTINCT COALESCE(brand_name, 'unknown') AS brand_name FROM raw)
                SELECT
                ROW_NUMBER() OVER (ORDER BY brand_name)        AS brand_id,
                brand_name FROM distinct_brands""")

#Number of rows:
n_rows = conn.execute("""SELECT COUNT(*) FROM brand_table""").fetchone()[0]
print(f"Number of 'brand_table' rows: {n_rows}\n")

#Number of unique IDs:
n_ids = conn.execute("""SELECT COUNT(DISTINCT brand_id) FROM brand_table""").fetchone()[0]
print(f"Number of 'brand_table' ids: {n_ids}\n")

#Is the name 'unknown' in table:
unk_check = conn.execute("""SELECT COUNT(*) FROM brand_table WHERE brand_name = 'unknown'""").fetchone()[0]
print(f"Is 'unknown' in the table: {unk_check}\n")

#The .head()
few_rows = conn.execute("""SELECT * FROM brand_table LIMIT 5""").df()
print(f"A few normal rows from 'brand_table':")
print(few_rows.to_string(index=False),"\n")





###  ####