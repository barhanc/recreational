/*
 Assume you're given a table on Walmart user transactions. Based on their most recent transaction
 date, write a query that retrieve the users along with the number of products they bought.
 
 Output the user's most recent transaction date, user ID, and the number of products, sorted in
 chronological order by the transaction date. 
 */
WITH most_recent_transaction AS (
    SELECT
        user_id,
        MAX(transaction_date) AS most_recent_date
    FROM
        user_transactions
    GROUP BY
        user_id
)
SELECT
    transaction_date,
    user_transactions.user_id,
    COUNT(user_transactions.user_id)
FROM
    user_transactions
    INNER JOIN most_recent_transaction ON user_transactions.user_id = most_recent_transaction.user_id
    AND user_transactions.transaction_date = most_recent_transaction.most_recent_date
GROUP BY
    transaction_date,
    user_transactions.user_id
ORDER BY
    1,
    2