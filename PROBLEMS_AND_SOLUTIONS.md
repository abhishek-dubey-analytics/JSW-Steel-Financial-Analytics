# Problems found and how they were fixed

Method: the same numbers were rebuilt in four tools (Excel, MySQL, Python, Power BI) and compared with JSW Steel's consolidated annual reports. Any disagreement was treated as a defect.

## 1. EBITDA included a one-time gain
- **What happened:** EBITDA was calculated as profit before tax + finance costs + depreciation − other income. Profit before tax includes exceptional items, so FY26 EBITDA came out at INR 46,705 cr.
- **Found by:** comparing with the company-reported EBITDA (INR 29,821 cr).
- **Fix:** EBITDA = profit before exceptional items and tax + finance costs + depreciation − other income − share of JV profit/(loss). It now equals the reported EBITDA for FY22–FY26 (39,007 / 18,547 / 28,236 / 22,904 / 29,821), with a check row in the workbook.

## 2. Borrowings used two definitions
- **What happened:** aggregator borrowings included lease liabilities (FY22, FY23, FY26) while FY24 and FY25 excluded them.
- **Fix:** all years use non-current plus current borrowings from the consolidated balance sheet: 69,975 / 78,842 / 85,575 / 95,957 / 95,532. Debt to equity became 1.04 / 1.20 / 1.10 / 1.21 / 0.95.

## 3. Cash-flow lines differed from the reports
- **What happened:** investing cash flow and net change in cash from the aggregator differed from the cash-flow statements (for example FY26 investing +18,560 vs +18,690 reported).
- **Fix:** replaced with report values; added cash purchases of property, plant and equipment and sale proceeds. Net capex (purchases less proceeds) reconciles exactly to the aggregator's free cash flow, so free cash flow = operating cash flow − net capex.

## 4. Mislabelled and duplicated rows
- **What happened:** FY22–FY24 "total income" held revenue from operations; an "India finished steel exports" row held JSW's own sales volumes.
- **Fix:** relabelled the first, removed the second and restored the verified FY26 figure. Both were caught by comparing to expected values.

## 5. Data-quality measure was wrong
- **What happened:** the "tied rows" measure searched for "tied to annual report", which also matches "not yet tied to annual report". It showed 63% tied when the true figure was 0.
- **Fix:** exclude "not yet tied" in the DAX filter; the status grouping column handles blank and non-blank statuses separately.

## 6. MySQL showed 21 rows instead of 249
- **What happened:** the import wizard's "Truncate table before import" option was on, so each file emptied the table and only the last file (21 rows) remained.
- **Fix:** import one combined file once, then check counts by dataset (249 total).

## 7. Power BI chart showed "data labels were modified"
- **What happened:** label settings copied between duplicated charts went out of sync with the fields.
- **Fix:** rebuilt the chart and applied label settings series by series.

## Lessons
- Reconcile every number in at least two tools before building visuals on it.
- Keep a verification status on every row, and show it in the report.
- Define each metric once (EBITDA, borrowings, capex) and write the definition on the dashboard.
