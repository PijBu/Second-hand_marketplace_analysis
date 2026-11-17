WITH with_category_median AS (SELECT listing_id, item_condition_id, category_id, price,
                                     MEDIAN(price) OVER (Partition BY category_id) AS category_median
                                     FROM listing_table WHERE category_id IS NOT NULL),
with_relative_price AS (SELECT item_condition_id, price, (price / category_median) AS cat_relative_price FROM with_category_median),
condition_stat AS (SELECT item_condition_id, COUNT(*) AS num_listings, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS "median_price",
                PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY cat_relative_price) AS "median_cat_relative_price"
                FROM with_relative_price GROUP BY item_condition_id)
SELECT item_condition_id, num_listings, median_price, median_cat_relative_price,
       median_cat_relative_price / FIRST_VALUE(median_cat_relative_price) OVER (ORDER BY item_condition_id) AS vs_condition_1 FROM condition_stat ORDER BY item_condition_id