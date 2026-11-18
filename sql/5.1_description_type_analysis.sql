WITH with_category_median AS (SELECT description_type, category_id, price,
                                     MEDIAN(price) OVER (Partition BY category_id) AS category_median
                                     FROM listing_table WHERE category_id IS NOT NULL),
with_relative_price AS (SELECT description_type, price, (price / category_median) AS cat_relative_price FROM with_category_median),
description_stat AS (SELECT description_type, COUNT(*) AS num_listings, MEDIAN(price) AS median_price, MEDIAN(cat_relative_price) AS median_cat_relative_price
                FROM with_relative_price GROUP BY description_type)
SELECT description_type, num_listings, median_price, median_cat_relative_price FROM description_stat