SELECT
    shipping,
    CASE WHEN shipping = 1 THEN 'seller pays' ELSE 'buyer pays' END     AS shipping_paid_by,
    COUNT(*)                                                            AS number_of_items,
    MEDIAN(price)                                                       AS median_price
    FROM listing_table WHERE category_id IS NOT NULL GROUP BY shipping ORDER BY shipping DESC