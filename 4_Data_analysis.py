import glob
import duckdb
import pandas as pd

path = glob.glob("data/raw/*.tsv")[0]

conn = duckdb.connect("data/marketplace.duckdb")
conn.execute(f"CREATE OR REPLACE VIEW raw AS SELECT * FROM read_csv_auto('{path}')")

#Top category analysis
query_0 = open("sql/1.1_top_cat_analysis.sql").read()
top_cat_analysis = conn.execute(query_0).df()
print("Top category price analysis")
print(top_cat_analysis.to_string(),"\n")

#Mid category analysis
query_1 = open("sql/1.2_mid_cat_analysis.sql").read()
mid_cat_analysis = conn.execute(query_1).df()
print("Mid category price analysis")
print(mid_cat_analysis.to_string(),"\n")



#Brand price analysis
query_2 = open("sql/2.1_brand_analysis.sql").read()
brand_cat_analysis = conn.execute(query_2).df()
print("Brand category price analysis","\n")
print("Top 10 brands")
print(brand_cat_analysis.head(10).to_string(),"\n")
print("Bottom 10 brands")
print(brand_cat_analysis.tail(10).to_string(),"\n")
print("Unknown brand")
print(brand_cat_analysis[brand_cat_analysis["brand_name"] == "unknown"].to_string(index=False),"\n")



#Condition price analysis
query_3 = open("sql/3.1_condition_analysis.sql").read()
condition_analysis = conn.execute(query_3).df()
print("Condition price analysis")
print(condition_analysis.to_string(index=False),"\n")

#Checking whether condition 5 is concentrated in expensive categories
cond_hyp_test_1 = conn.execute("""SELECT 
                                    c.category_top,
                                    COUNT(*) / SUM(COUNT(*)) OVER ()                                        AS share_all,
                                    COUNT(*) FILTER (WHERE l.item_condition_id = 5)
                                        / SUM(COUNT(*) FILTER (WHERE l.item_condition_id = 5)) OVER ()      AS share_condition_5,
                                    share_condition_5 / share_all                                           AS overrepresentation_time
                                FROM listing_table AS l 
                                INNER JOIN category_table AS c ON l.category_id = c.category_id
                                GROUP BY c.category_top ORDER BY share_condition_5 DESC""").df()
print("Seeing the representation of categories in condition 5")
print(cond_hyp_test_1.to_string(index=False),"\n")

cond_hyp_test_2 = conn.execute("""SELECT 
                                    c.category_low,
                                    COUNT(*) FILTER (WHERE l.item_condition_id = 5)                             AS condition_5_count,
                                    MEDIAN(l.price)                                                             AS median_price_all,
                                    MEDIAN(l.price) FILTER (WHERE l.item_condition_id = 5)                      AS median_price_condition_5
                                FROM listing_table AS l 
                                INNER JOIN category_table AS c ON l.category_id = c.category_id WHERE category_top = 'Electronics'
                                GROUP BY c.category_low ORDER BY condition_5_count DESC""").df()
print("Seeing if condition 5 items are concentrated in expensive categories")
print(cond_hyp_test_2.to_string(),"\n")



#Shipping price analysis, when grouped by shipping
query_4 = open("sql/4.1_shipping_analysis.sql").read()
shpping_group_by_shipping = conn.execute(query_4).df()
print("Shipping price analysis, when grouped by shipping")
print(shpping_group_by_shipping.to_string(index=False),"\n")

#Shipping price analysis, when grouped by price categories
query_5 = open("sql/4.2_shipping_by_price_analysis.sql").read()
shipping_group_price_cat = conn.execute(query_5).df()
print("Shipping price analysis, when grouped by price categories")
print(shipping_group_price_cat.to_string(index=False),"\n")

#Shipping price analysis, when grouped by categories
query_6 = open("sql/4.3_shipping_by_catgeory_analysis.sql").read()
shipping_group_cat = conn.execute(query_6).df()
print("Shipping price analysis, when grouped by categories")
print(shipping_group_cat.to_string(index=False),"\n")



#Description price analysis by description type
query_7 = open("sql/5.1_description_type_analysis.sql").read()
description_type_analysis = conn.execute(query_7).df()
print("Description price analysis by description type")
print(description_type_analysis.to_string(index=False),"\n")

#Description price analysis by length of the description
query_8 = open("sql/5.2_description_length_analysis.sql").read()
description_length_analysis = conn.execute(query_8).df()
print("Description price analysis by description length")
print(description_length_analysis.to_string(index=False),"\n")


conn.close()