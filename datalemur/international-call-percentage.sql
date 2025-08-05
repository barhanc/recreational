/*
 A phone call is considered an international call when the person calling is in a different country
 than the person receiving the call.
 
 What percentage of phone calls are international? Round the result to 1 decimal.
 
 Assumption:
 
 The caller_id in phone_info table refers to both the caller and receiver.
 */
SELECT
    ROUND(
        SUM(
            CASE
                WHEN callers.country_id != receivers.country_id THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        1
    )
FROM
    phone_calls
    LEFT JOIN phone_info AS callers ON phone_calls.caller_id = callers.caller_id
    LEFT JOIN phone_info AS receivers ON phone_calls.receiver_id = receivers.caller_id