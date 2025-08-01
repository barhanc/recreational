/*
 Assume you're given two tables containing data about Facebook Pages and their respective likes (as
 in "Like a Facebook Page").
 
 Write a query to return the IDs of the Facebook pages that have zero likes. The output should be
 sorted in ascending order based on the page IDs.
 */
SELECT
    pages.page_id
FROM
    pages
    LEFT JOIN page_likes ON pages.page_id = page_likes.page_id
GROUP BY
    pages.page_id
HAVING
    COUNT(page_likes.user_id) = 0
ORDER BY
    1;