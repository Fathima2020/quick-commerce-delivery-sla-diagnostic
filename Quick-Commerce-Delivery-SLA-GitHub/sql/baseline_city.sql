-- Question: What is SLA compliance by city?
SELECT city, COUNT(*) AS delivered_orders,
       SUM(CASE WHEN CAST(delivery_minutes AS REAL) <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
       ROUND(100.0 * SUM(CASE WHEN CAST(delivery_minutes AS REAL) <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean WHERE status = 'delivered'
GROUP BY city ORDER BY city;
