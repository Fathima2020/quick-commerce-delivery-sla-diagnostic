-- Question: Which dark-store clusters have the highest late-delivery rate within each city?
WITH cluster_stats AS (
 SELECT city, cluster, COUNT(*) AS delivered_orders,
        SUM(CASE WHEN CAST(delivery_minutes AS REAL) > 10 THEN 1 ELSE 0 END) AS late_orders,
        1.0 * SUM(CASE WHEN CAST(delivery_minutes AS REAL) > 10 THEN 1 ELSE 0 END)/COUNT(*) AS late_rate,
        100.0 * AVG(CASE WHEN CAST(delivery_minutes AS REAL) <= 10 THEN 1.0 ELSE 0.0 END) AS compliance_pct
 FROM orders_clean WHERE status = 'delivered'
 GROUP BY city, cluster
)
SELECT city, cluster, delivered_orders, late_orders, ROUND(compliance_pct,2) AS compliance_pct,
       ROUND(100*late_rate,2) AS late_rate_pct,
       DENSE_RANK() OVER (PARTITION BY city ORDER BY late_rate DESC) AS worst_to_best_rank
FROM cluster_stats ORDER BY city, worst_to_best_rank;
