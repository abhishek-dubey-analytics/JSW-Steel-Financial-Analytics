# Data dictionary (`data/fact_metrics.csv`)
| Column | Meaning |
|---|---|
| Company | JSW Steel Limited (consolidated); "India (market data)" for exchange-rate rows |
| Dataset | Profit_Loss, Balance_Sheet, Cash_Flow, Operational, Steel_Industry |
| Metric | Name of the line item or measure |
| Financial_Year | FY2022–FY2026 (FY ends 31 March); CY2021–CY2025 for calendar-year exchange rates |
| Value | Numeric value in the unit shown |
| Unit | INR crore, million tonnes, MTPA, %, days, INR per tonne |
| Basis | Consolidated (or calendar-year for exchange rates) |
| Data_Type | Reported (annual report), Calculated, Reported (company/government via press), etc. |
| Source_URL | Where the value came from |
| Verification_Status | "Tied to annual report FY2022-FY2026 (...)", "Aggregator only (...)", "Company disclosure via press/exchange", "Government source", or a note on user-added values |
| Notes | Definitions, caveats and reconciliation notes |

Use `Financial_Year LIKE 'FY%'` to exclude calendar-year exchange-rate rows from financial-year analysis.
