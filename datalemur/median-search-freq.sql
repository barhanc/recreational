/*
 Google's marketing team is making a Superbowl commercial and needs a simple statistic to put on
 their TV ad: the median number of searches a person made last year.
 
 However, at Google scale, querying the 2 trillion searches is too costly. Luckily, you have access
 to the summary table which tells you the number of searches made last year and how many Google users
 fall into that bucket.
 
 Write a query to report the median of searches made by a user. Round the median to one decimal
 point.
 */
WITH cdf AS (
    SELECT
        searches,
        num_users,
        SUM(num_users) OVER (
            ORDER BY
                searches
        ) AS running_sum
    FROM
        search_frequency
),
normalizing_const AS (
    SELECT
        SUM(num_users)
    FROM
        search_frequency
)
SELECT
    num_users + 0.5
FROM
    cdf
WHERE
    2 * running_sum = (
        SELECT
            *
        FROM
            normalizing_const
    )