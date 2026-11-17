WITH with_category_median AS (SELECT shipping, category_id, price,
                                     MEDIAN(price) OVER (Partition BY category_id) AS category_median
                                     FROM listing_table WHERE category_id IS NOT NULL),
with_relative_price AS (SELECT shipping, category_id, (price / category_median) AS cat_relative_price FROM with_category_median),
shipping_stat AS (SELECT shipping, COUNT(*) AS num_listings, MEDIAN(cat_relative_price) AS median_cat_relative_price
                FROM with_relative_price GROUP BY shipping)
SELECT shipping, CASE WHEN shipping = 1 THEN 'seller pays' ELSE 'buyer pays' END AS shipping_paid_by, num_listings, median_cat_relative_price FROM shipping_stat
        ORDER BY shipping DESC