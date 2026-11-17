SELECT
    CASE WHEN price < 10 THEN '1: under 10'
         WHEN  price < 20 THEN '2: 10-20'
         WHEN  price < 50 THEN '3: 20-50'
         WHEN  price < 100 THEN '4: 50-100'
         ELSE '5: above 100' END AS price_category_dollar,
    COUNT(*)                                        AS num_listings,
    COUNT(*) FILTER (WHERE shipping = 1) / COUNT(*) AS part_where_seller_pays_for_shipping
    FROM listing_table WHERE category_id IS NOT NULL GROUP BY price_category_dollar ORDER BY price_category_dollar ASC