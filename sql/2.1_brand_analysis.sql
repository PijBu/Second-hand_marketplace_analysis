WITH with_category_median AS (SELECT listing_id, brand_id, category_id, price,
                                     MEDIAN(price) OVER (Partition BY category_id) AS category_median
                                     FROM listing_table WHERE category_id IS NOT NULL),
with_relative_price AS (SELECT brand_id, (price / category_median) AS cat_relative_price FROM with_category_median),
brand_stat AS (SELECT brand_name, COUNT(*) AS num_listings, MEDIAN(cat_relative_price) AS median_cat_relative_price
                FROM with_relative_price AS l INNER JOIN brand_table AS b ON l.brand_id = b.brand_id GROUP BY brand_name HAVING COUNT(*) >= 100)
SELECT brand_name, num_listings, median_cat_relative_price, RANK() OVER (ORDER BY median_cat_relative_price DESC) AS premium_rank FROM brand_stat
    ORDER BY premium_rank