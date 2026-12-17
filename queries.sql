-- Which years did Kazakhstan's economy shrink? (worst first)
SELECT year, value
FROM indicators
WHERE country = 'KAZ' AND indicator = 'growth_pct' AND value < 0
ORDER BY value ASC;

--Average tenge exchange rate for each year--
SELECT EXTRACT(YEAR FROM date) AS year, AVG(rate) AS avg_rate
FROM exchange_rates
WHERE currency = 'KZT'
GROUP BY year
ORDER BY year;

-- Joined with exchange rates to get average exchange rate for each year -- 
SELECT year, value AS gdp, AVG(rate) AS avg_rate
FROM indicators
JOIN exchange_rates ON year = EXTRACT(YEAR FROM date)
WHERE country = 'KAZ' AND indicator = 'gdp_usd' AND currency = 'KZT'
GROUP BY year, value
ORDER BY year;