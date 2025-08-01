/*
 IBM is analyzing how their employees are utilizing the Db2 database by tracking the SQL queries
 executed by their employees. The objective is to generate data to populate a histogram that shows
 the number of unique queries run by employees during the third quarter of 2023 (July to September).
 Additionally, it should count the number of employees who did not run any queries during this
 period.
 
 Display the number of unique queries as histogram categories, along with the count of employees who
 executed that number of unique queries.
 */
WITH cte AS (
    SELECT
        employees.employee_id,
        SUM(
            CASE
                WHEN query_id IS NULL THEN 0
                ELSE 1
            END
        ) AS unique_queries
    FROM
        employees
        LEFT JOIN queries ON employees.employee_id = queries.employee_id
        AND query_starttime BETWEEN '2023-07-01' :: DATE
        AND '2023-10-01' :: DATE
    GROUP BY
        employees.employee_id
)
SELECT
    unique_queries,
    COUNT(*)
FROM
    cte
GROUP BY
    unique_queries
ORDER BY
    1