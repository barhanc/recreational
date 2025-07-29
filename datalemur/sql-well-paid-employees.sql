/*
 Companies often perform salary analyses to ensure fair compensation practices. One useful analysis
 is to check if there are any employees earning more than their direct managers.
 
 As a HR Analyst, you're asked to identify all employees who earn more than their direct managers.
 The result should include the employee's ID and name.
 */
SELECT
    employee.employee_id,
    employee.name
FROM
    employee
    INNER JOIN employee AS manager ON employee.manager_id = manager.employee_id
WHERE
    employee.salary > manager.salary;