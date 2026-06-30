SELECT
    Country,
    ROUND(SUM(TotalAmount),2) AS Revenue
FROM retail
GROUP BY Country
ORDER BY Revenue DESC;