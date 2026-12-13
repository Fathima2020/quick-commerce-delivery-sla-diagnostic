# Dashboard Specification – Quick-Commerce Delivery SLA Diagnostic

Canvas: 1200 × 768. Audience: regional operations director and city operations heads.
KPI definition: delivered orders with delivery_minutes <= 10 divided by all delivered orders.
Target: 90% (planning assumption in the assignment).

## C1. Five worksheets

| Worksheet | Question answered | Chart type | Columns shelf | Rows shelf | Marks (colour) | Filters | Values shown |
|---|---|---|---|---|---|---|---|
| 1. SLA KPI | Are we meeting the 90% target? | KPI big number with target reference | None | None | Compliance value; red below 90%, green at/above 90% | City | Overall 84.26%; target 90% |
| 2. Weekly trend | Is performance changing week to week? | Line chart | Assignment week | Compliance % | Line by week | City, date | W1: 86.51%, W2: 85.52%, W3: 83.73%, W4: 81.26% |
| 3. Day-part | Which time window has the weakest SLA? | Horizontal bar | Compliance % | Day-part | Red below target, green at/above | City | Morning: 92.19%, Midday: 92.62%, Afternoon: 92.83%, Evening: 70.26%, Night: 92.89% |
| 4. Cluster | Which clusters need attention? | Horizontal bar | Compliance % | Cluster | Red below 90%, green at/above 90% | City, Top-N parameter | Bengaluru – Whitefield: 74.46% compliance, 242.9 excess late orders; Bengaluru – Koramangala: 88.31% compliance, -100.4 excess late orders; Bengaluru – Indiranagar: 88.50% compliance, -101.7 excess late orders; Bengaluru – HSR Layout: 88.53% compliance, -105.7 excess late orders; Mumbai – Lower Parel: 83.43% compliance, 21.0 excess late orders; Mumbai – Andheri West: 83.62% compliance, 15.7 excess late orders; Mumbai – Powai: 83.66% compliance, 14.7 excess late orders; Mumbai – Bandra: 83.72% compliance, 13.4 excess late orders |
| 5. Category | Which categories have lower compliance? | Horizontal bar | Compliance % | Category | Single neutral category palette; highlight below-target values | City | Fruits & Vegetables: 80.07%, Ice Cream & Frozen: 83.07%, Personal Care & Household: 84.82%, Grocery & Staples: 85.56%, Dairy & Bakery: 85.95%, Snacks & Beverages: 86.06% |

## C2. Interactivity and annotations

- City filter: apply to all five worksheets; values Mumbai and Bengaluru.
- Top-N parameter: integer; current value 5; minimum 3; maximum 8. Use it to limit the cluster chart to the top N clusters by excess late orders, not by raw order count.
- Mark annotation (overall KPI): “Overall SLA compliance is 84.26%, below the 90% planning target.”
- Point annotation (weekly trend, Week 4): “Week 4 compliance is 81.26%, down from 86.51% in Week 1.”
- Area annotation (Evening bar): “Evening compliance is 70.26%; all other day-parts are above 90%.”

## C3. Layout and refresh

Placement order on 1200 × 768:
1. Header/title and date range (top, full width): establishes scope.
2. KPI card and 90% target indicator (upper row): answers the primary question immediately.
3. Weekly trend (middle left): shows direction and timing.
4. Day-part and cluster charts (middle right / lower row): directs attention to actionable operational segments.
5. Category chart and filters (bottom): supports deeper exploration after the main diagnosis.

Refresh recommendation: daily, after the prior day's orders have settled and quality checks pass. Real-time refresh is not justified for a four-week diagnostic review because it adds infrastructure and monitoring cost, while operational decisions in this brief are regional review actions rather than live dispatch interventions.
