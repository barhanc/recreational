/*
 Your team at JPMorgan Chase is soon launching a new credit card. You are asked to estimate how many
 cards you'll issue in the first month.
 
 Before you can answer this question, you want to first get some perspective on how well new credit
 card launches typically do in their first month.
 
 Write a query that outputs the name of the credit card, and how many cards were issued in its launch
 month. The launch month is the earliest record in the monthly_cards_issued table for a given card.
 Order the results starting from the biggest issued amount.
 */
WITH card_release AS (
    SELECT
        card_name,
        MIN(MAKE_DATE(issue_year, issue_month, 1)) AS release_date
    FROM
        monthly_cards_issued
    GROUP BY
        card_name
)
SELECT
    card_release.card_name,
    issued_amount
FROM
    monthly_cards_issued
    INNER JOIN card_release ON monthly_cards_issued.card_name = card_release.card_name
    AND MAKE_DATE(issue_year, issue_month, 1) = card_release.release_date
ORDER BY
    2 DESC