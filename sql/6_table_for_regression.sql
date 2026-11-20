SELECT
    l.category_id,
    LN(price)                                                               AS log_price,

    CASE WHEN l.item_condition_id = 2 THEN 1 ELSE 0 END                     AS cond_2,
    CASE WHEN l.item_condition_id = 3 THEN 1 ELSE 0 END                     AS cond_3,
    CASE WHEN l.item_condition_id = 4 THEN 1 ELSE 0 END                     AS cond_4,
    CASE WHEN l.item_condition_id = 5 THEN 1 ELSE 0 END                     AS cond_5,

    l.shipping                                                              AS seller_pays_shipping,

    CASE WHEN l.description_type = 'minimal'    THEN 1 ELSE 0 END           AS desc_minimal,
    CASE WHEN l.description_type = 'placeholder' THEN 1 ELSE 0 END          AS desc_placeholder,

    CASE WHEN b.brand_name = 'unknown' THEN 1 ELSE 0 END                    AS brand_unknown

FROM listing_table as l INNER JOIN brand_table AS b on l.brand_id = b.brand_id
WHERE l.category_id IS NOT NULL