/*
 Assume you are given the table below on Uber transactions made by users. Write a query to obtain the
 third transaction of every user. Output the user id, spend and transaction date.
 */
SELECT
    user_id,
    spend,
    transaction_date
FROM
    transactions AS t1
WHERE
    transaction_date = (
        SELECT
            transaction_date
        FROM
            transactions AS t2
        WHERE
            t1.user_id = t2.user_id
        ORDER BY 
            1 
        OFFSET 
            2
        LIMIT
            1
    )