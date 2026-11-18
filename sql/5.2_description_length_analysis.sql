WITH description_length AS (SELECT description_type, LENGTH(item_description) as length_description, price, MEDIAN(price) OVER (Partition BY category_id) AS category_median
                                     FROM listing_table WHERE category_id IS NOT NULL),
with_relative_price AS (SELECT length_description, description_type, (price / category_median) AS cat_relative_price FROM description_length),
description_stat AS (SELECT
                        CASE WHEN length_description < 50 THEN '1: below 50'
                        WHEN length_description < 100 THEN '2: 50-100'
                        WHEN length_description < 250 THEN '3: 100-250'
                        WHEN length_description < 500 THEN '4: 250-500'
                        ELSE '5: above 500' END AS character_description_count,
                        COUNT(*) AS num_listings,
                        MEDIAN(cat_relative_price) AS median_cat_relative_price
                     FROM with_relative_price WHERE description_type = 'real' GROUP BY character_description_count)
SELECT character_description_count, num_listings, median_cat_relative_price FROM description_stat ORDER BY character_description_count DESC