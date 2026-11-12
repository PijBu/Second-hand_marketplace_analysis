import glob
import duckdb

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect()
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")


#Checking how many rows have price 0
price_0 = conn.execute("""SELECT COUNT(*) FROM raw WHERE "price" = 0""").fetchone()[0]
print(f"Price 0 appears: {price_0} times\n")


#Price distribution
mean_p = conn.execute("""SELECT AVG(price) AS mean_price FROM raw WHERE price > 0""").fetchone()[0]
print(f"Mean price: {mean_p}")

median_p = conn.execute("""SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS median_price FROM raw WHERE price > 0""").fetchone()[0]
print(f"Median price: {median_p}")

max_p = conn.execute("""SELECT MAX(price) FROM raw""").fetchone()[0]
print(f"Max price: {max_p}\n")

percentiles = conn.execute("""SELECT PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price) AS "0.25_percentile",
                            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS "0.5_percentile",
                            PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price) AS "0.75_percentile",
                            PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY price) AS "0.9_percentile",
                            PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY price) AS "0.99_percentile" FROM raw WHERE price > 0""").df()
print("Percentile table")
print(percentiles.to_string(index=False),"\n")


#Investigating item descriptions
top_descr = conn.execute("""SELECT item_description, COUNT(*) AS n FROM raw GROUP BY item_description ORDER BY n DESC LIMIT 10""").df()
print("Top 10 descriptions:")
print(top_descr.to_string(index=False),"\n")


#Investigating categories
category_count = conn.execute("""SELECT LENGTH(category_name) - LENGTH(REPLACE(category_name, '/', '')) AS n_slashes,
                              COUNT(*) AS n_listings, COUNT(DISTINCT category_name) AS n_categories FROM raw
                              GROUP BY n_slashes ORDER BY n_slashes""").df()
print("Category levels:")
print(category_count.to_string(index=False),"\n")

odd_categories = conn.execute("""SELECT category_name, COUNT(*) AS n FROM raw
                              WHERE LENGTH(category_name) - LENGTH(REPLACE(category_name, '/', '')) > 2
                              GROUP BY category_name ORDER BY n DESC""").df()
print("Odd categories:")
print(odd_categories.to_string(index=False),"\n")



conn.close()