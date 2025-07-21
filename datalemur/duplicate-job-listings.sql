/*
 Assume you're given a table containing job postings from various companies on the LinkedIn
 platform. Write a query to retrieve the count of companies that have posted duplicate job listings.
 
 Definition:
 
 Duplicate job listings are defined as two job listings within the same company that share identical
 titles and descriptions.
 */
SELECT
    COUNT(company_id) - COUNT(DISTINCT (company_id, title, description))
FROM
    job_listings