-- Question: What is SLA compliance by assignment week?
WITH weekly AS (
 SELECT *, CAST(STRFTIME('%W', order_ts) AS INTEGER) AS calendar_week
 FROM orders_clean WHERE status = 'delivered'
)
SELECT calendar_week, calendar_week - 43 AS assignment_week,
       COUNT(*) AS delivered_orders,
       ROUND(100.0 * AVG(CASE WHEN CAST(delivery_minutes AS REAL) <= 10 THEN 1.0 ELSE 0.0 END), 2) AS compliance_pct
FROM weekly GROUP BY calendar_week ORDER BY calendar_week;
