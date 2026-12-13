# E1. Decision Memo
**To:** Regional Operations Director
**Subject:** Four-week 10-minute delivery SLA diagnostic, Mumbai and Bengaluru
**Period:** 2–29 November 2026

## Decision Required
Approve targeted validation and short operational tests for the Evening period, Bengaluru – Whitefield, and Mumbai – Fruits & Vegetables. Do not approve a store closure or attribute delays to rider shortages on this dataset alone.

## What We Found
Overall delivered-order SLA compliance is 84.26%, below the 90% planning target. Week 1 compliance was 86.51% and Week 4 was 81.26%, a decline of 5.25 percentage points. Evening compliance is much weaker than the other day-parts. Whitefield is the standout cluster in Bengaluru. Mumbai Fruits & Vegetables is the largest city-category pattern by excess late orders.

## Evidence
| Pattern | Orders | Compliance | Excess late orders |
|---|---:|---:|---:|
| Evening day-part | 7,387 | 70.26% | 1034.0 |
| Bengaluru – Whitefield | 2,478 | 74.46% | 242.9 |
| Mumbai – Fruits & Vegetables | 1,968 | 74.34% | 195.1 |

The 95% confidence intervals for all three B4 comparisons exclude zero using the assignment's 1.96 × SE method. Ice Cream & Frozen appears weaker than Grocery & Staples across all hours, but the comparison outside Evening has a confidence interval that includes zero; it is not established as a separate all-hours bottleneck.

## Recommendation
- **Validate** Evening order volume, preparation stages and staffing records by **city operations heads**, by **18 December 2026**.
- **Audit** Whitefield route distances, store handoff and dispatch timestamps by the **Bengaluru operations head**, by **18 December 2026**.
- **Review** Mumbai Fruits & Vegetables picking and packing workflow with the **Mumbai operations head**, by **18 December 2026**.
- **Run** a one-week controlled operational test and compare SLA compliance with the same day-part baseline, owned by **dark-store managers**, by **28 December 2026**.

## Next Steps
Add rider, staffing, weather, traffic, picking-start and dispatch timestamps to the next diagnostic dataset. Review results weekly against the 90% target.

## Limitations
The data is synthetic and contains no rider, staffing, weather, traffic or process-stage fields. All explanations about causes are **Hypothesis**; cause unknown. The results do not represent actual Blinkit operations.
