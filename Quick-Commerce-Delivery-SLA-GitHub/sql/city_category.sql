-- Question: Which city x category segments have the most excess late orders?
WITH base AS (
 SELECT COUNT(*) AS n, 1.0*SUM(CASE WHEN CAST(delivery_minutes AS REAL)>10 THEN 1 ELSE 0 END)/COUNT(*) AS late_rate
 FROM orders_clean WHERE status='delivered'
), seg AS (
 SELECT city, category, COUNT(*) AS orders,
        SUM(CASE WHEN CAST(delivery_minutes AS REAL)>10 THEN 1 ELSE 0 END) AS late_orders,
        AVG(CASE WHEN CAST(delivery_minutes AS REAL)<=10 THEN 1.0 ELSE 0.0 END) AS compliance
 FROM orders_clean WHERE status='delivered' GROUP BY city, category
)
SELECT city, category, orders, late_orders, ROUND(100*compliance,2) AS compliance_pct,
       ROUND(late_orders-orders*(SELECT late_rate FROM base),2) AS excess_late_orders
FROM seg ORDER BY excess_late_orders DESC;
