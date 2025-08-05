/*
 Assume you're given a table containing data on Amazon customers and their spending on products in
 different category, write a query to identify the top two highest-grossing products within each
 category in the year 2022. The output should include the category, product, and total spend.
 */
WITH total_spend AS (
    SELECT
        category,
        product,
        SUM(spend) AS total
    FROM
        product_spend
    WHERE
        EXTRACT(
            YEAR
            FROM
                transaction_date
        ) = 2022
    GROUP BY
        category,
        product
    ORDER BY
        1,
        3 DESC
)
SELECT
    category,
    product,
    total
FROM
    total_spend AS t1
WHERE
    product IN (
        SELECT
            product
        FROM
            total_spend AS t2
        WHERE
            t1.category = t2.category
        LIMIT
            2
    )