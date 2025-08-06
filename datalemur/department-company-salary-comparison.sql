/*
 You work as a data analyst for a FAANG company that tracks employee salaries over time. The company
 wants to understand how the average salary in each department compares to the company's overall
 average salary each month.
 
 Write a query to compare the average salary of employees in each department to the company's average
 salary for March 2024. Return the comparison result as 'higher', 'lower', or 'same' for each
 department. Display the department ID, payment month (in MM-YYYY format), and the comparison result.
 */
WITH department_salary AS (
    SELECT
        department_id,
        payment_date,
        AVG(amount) AS department_avg
    FROM
        employee AS e
        LEFT JOIN salary AS s ON e.employee_id = s.employee_id
        AND s.payment_date BETWEEN '2024-03-01' :: DATE
        AND '2024-04-01' :: DATE
    GROUP BY
        department_id,
        payment_date
),
company_avg AS (
    SELECT
        AVG(amount)
    FROM
        salary
    WHERE
        payment_date BETWEEN '2024-03-01' :: DATE
        AND '2024-04-01' :: DATE
)
SELECT
    department_id,
    '03-2024',
    CASE
        WHEN department_avg < (
            SELECT
                *
            FROM
                company_avg
        ) THEN 'lower'
        WHEN department_avg > (
            SELECT
                *
            FROM
                company_avg
        ) THEN 'higher'
        ELSE 'same'
    END
FROM
    department_salary