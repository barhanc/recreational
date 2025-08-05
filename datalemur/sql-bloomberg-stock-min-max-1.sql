/*
 The Bloomberg terminal is the go-to resource for financial professionals, offering convenient access
 to a wide array of financial datasets. As a Data Analyst at Bloomberg, you have access to historical
 data on stock performance.
 
 Currently, you're analyzing the highest and lowest open prices for each FAANG stock by month over
 the years.
 
 For each FAANG stock, display the ticker symbol, the month and year ('Mon-YYYY') with the
 corresponding highest and lowest open prices (refer to the Example Output format). Ensure that the
 results are sorted by ticker symbol.
 */
WITH ticker_min AS (
    SELECT
        ticker,
        MIN(open) AS lowest_open
    FROM
        stock_prices
    GROUP BY
        ticker
),
ticker_max AS (
    SELECT
        ticker,
        MAX(open) AS highest_open
    FROM
        stock_prices
    GROUP BY
        ticker
),
ticker_argmin AS (
    SELECT
        stock_prices.ticker,
        TO_CHAR(stock_prices.date, 'Mon-YYYY') AS lowest_mth,
        ticker_min.lowest_open
    FROM
        stock_prices
        INNER JOIN ticker_min ON stock_prices.ticker = ticker_min.ticker
        AND stock_prices.open = ticker_min.lowest_open
),
ticker_argmax AS (
    SELECT
        stock_prices.ticker,
        TO_CHAR(stock_prices.date, 'Mon-YYYY') AS highest_mth,
        ticker_max.highest_open
    FROM
        stock_prices
        INNER JOIN ticker_max ON stock_prices.ticker = ticker_max.ticker
        AND stock_prices.open = ticker_max.highest_open
)
SELECT
    ticker_argmax.ticker,
    highest_mth,
    highest_open,
    lowest_mth,
    lowest_open
FROM
    ticker_argmax
    INNER JOIN ticker_argmin ON ticker_argmin.ticker = ticker_argmax.ticker
ORDER BY
    1