/*
 Sometimes, payment transactions are repeated by accident; it could be due to user error, API
 failure or a retry error that causes a credit card to be charged twice.
 
 Using the transactions table, identify any payments made at the same merchant with the same credit
 card for the same amount within 10 minutes of each other. Count such repeated payments.
 
 Assumptions:
 
 The first transaction of such payments should not be counted as a repeated payment. This means, if
 there are two transactions performed by a merchant with the same credit card and for the same
 amount within 10 minutes, there will only be 1 repeated payment.
 */
SELECT
    COUNT(*)
FROM
    (
        SELECT
            merchant_id,
            credit_card_id,
            amount,
            transaction_timestamp
        FROM
            transactions AS t1
        WHERE
            EXISTS (
                SELECT
                    *
                FROM
                    transactions AS t2
                WHERE
                    t1.merchant_id = t2.merchant_id
                    AND t1.credit_card_id = t2.credit_card_id
                    AND t1.amount = t2.amount
                    AND t1.transaction_timestamp < t2.transaction_timestamp
                    AND t2.transaction_timestamp <= t1.transaction_timestamp + INTERVAL '10 min'
            )
    ) AS repeated_payments