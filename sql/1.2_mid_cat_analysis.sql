SELECT category_top, category_mid, COUNT(*) AS num_listings, PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price) AS "0.25_percentile",
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS "median",
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price) AS "0.75_percentile",
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price) -
        PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price) AS IQR
    FROM listing_table AS l
    INNER JOIN category_table AS c ON l.category_id = c.category_id
    GROUP BY category_top, category_mid  HAVING COUNT(*) >= 500
    ORDER BY median DESC