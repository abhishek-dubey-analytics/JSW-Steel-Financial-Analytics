# JSW Steel: Where Did the Profit Come From? (FY2022–FY2026)

**Five-year financial and operational analysis of JSW Steel Limited | Excel · MySQL · Python · Power BI**

Growth came from volume, not margin. This project rebuilds five years of JSW Steel's consolidated results, ties the headline numbers to the annual reports, and shows the findings in a five-page Power BI dashboard. Every data point carries a verification status.

> Personal analytics project. Not investment advice. Not affiliated with JSW Steel Limited.

![Growth and profitability](docs/images/dashboard_1_growth_profitability.png)

## Key findings
| Finding | Evidence |
|---|---|
| Revenue grew about 6.1% a year | INR 1,46,371 cr (FY22) to INR 1,85,470 cr (FY26) |
| Growth came from volume, not margin | Sales volume +63% (18.18 to 29.63 Mt); EBITDA per tonne −53% (INR 21,456 to INR 10,064) |
| FY23 margin collapse | EBITDA fell INR 20,460 cr: volume added INR 9,033 cr, lower per-tonne margins removed INR 29,493 cr |
| FY26 profit is flattered by a one-off | Reported PAT INR 25,508 cr includes a one-time INR 18,051 cr gain; normalised PAT is INR 8,698 cr |
| Leverage | Gross borrowings +37% (INR 69,975 cr to INR 95,532 cr) while debt to equity improved from 1.04 to 0.95; interest coverage fell from 6.6x to 1.6x (FY23, FY25) and recovered to 2.2x |
| Market share | JSW's share of India's crude steel output rose from 16.2% to 17.7% |

## Dashboard (Power BI, 5 pages)
| Page | What it answers |
|---|---|
| 1. Growth and Profitability | Revenue, EBITDA margin, reported vs normalised profit |
| 2. Unit Economics | Revenue and EBITDA per tonne, EBITDA bridge (volume vs margin) |
| 3. Leverage and Cash Flow | Debt to equity, interest coverage, operating cash flow, net capex, free cash flow |
| 4. Operations and Industry | Production vs capacity, utilisation, share of India crude steel |
| 5. Data Quality and Notes | How many data points are tied to annual reports, definitions, sources |

Full PDF: [`docs/JSW_Steel_Dashboard.pdf`](docs/JSW_Steel_Dashboard.pdf). Page images are in `docs/images/`.

## Problems I found and how I fixed them
The same numbers were rebuilt in Excel, MySQL, Python and Power BI and compared with the annual reports. Mismatches exposed these problems (details in [`docs/PROBLEMS_AND_SOLUTIONS.md`](docs/PROBLEMS_AND_SOLUTIONS.md)):

| # | Problem | Fix |
|---|---|---|
| 1 | EBITDA calculated from PBT included a one-time gain (FY26: INR 46,705 cr vs INR 29,821 cr reported) | Rebuilt with the company definition; matches reported EBITDA for all five years |
| 2 | Borrowings mixed two definitions (lease liabilities in some years) | Standardised to financial borrowings (FY26: INR 99,310 cr to INR 95,532 cr) |
| 3 | Aggregator cash-flow lines differed from the reports | Replaced with report values; free cash flow now reconciles to operating cash flow − net capex |
| 4 | Mislabelled and duplicated rows (revenue stored as "total income"; an exports row copied from volumes) | Caught by checking against expected values; corrected |
| 5 | The data-quality counter treated "not yet tied" as tied (63% instead of 0%) | Fixed the text match; page 5 now shows the true share |
| 6 | MySQL import kept 21 of 249 rows (the import wizard truncated the table on each file) | Imported one combined file; counts now match across all tools |

## Data and verification
- **One long table**: `data/fact_metrics.csv` with columns `Company, Dataset, Metric, Financial_Year, Value, Unit, Basis, Data_Type, Source_URL, Verification_Status, Notes`. 249 rows (244 financial-year rows plus 5 calendar-year exchange-rate rows).
- **Tied to JSW's consolidated annual reports (FY2022–FY2026):** revenue, EBITDA (derived from line items), finance costs, depreciation, profit before tax, profit after tax, borrowings, equity, total assets, and the cash-flow statement lines including capex.
- **Other sources:** production, sales and capacity from company releases; industry data from the Ministry of Steel; exchange rates from the RBI.
- **Supporting rows from Screener.in** (for example working-capital days, tax rate, captive ore self-sufficiency) are flagged `Aggregator only` in `Verification_Status`. They are not used by the dashboard except captive ore self-sufficiency on page 4.
- **47.1% of data points are tied to annual reports today.** Page 5 shows this, and it updates when the status text changes.

## Repository layout
```
data/      fact_metrics.csv (long-format dataset with sources and verification status)
sql/       MySQL: table, checks, analysis queries
python/    steel_analysis.py (ratios, CAGR, profit quality, charts)
excel/     workbook with live-formula ratios, DuPont, EBITDA bridge, check rows
powerbi/   theme file
docs/      dashboard PDF, page images, problems and solutions, data dictionary
```

## How to reproduce
1. **MySQL 8.0+:** run `sql/01_create_table.sql`; import `data/fact_metrics.csv` once with Workbench's Table Data Import Wizard (existing table); run `sql/02_checks.sql` (expect 249 rows) and `sql/03_analysis.sql`.
2. **Python 3.10+:** `pip install -r requirements.txt`, then `python python/steel_analysis.py`. It prints the ratio table and saves four charts to `python/output/`.
3. **Power BI:** load `data/fact_metrics.csv`, keep rows where `Financial_Year` begins with `FY`, create a year table (`FY`, `FY_Index`) and relate it to `Financial_Year`. DAX measures are described in `docs/PROBLEMS_AND_SOLUTIONS.md` and the dashboard page notes.

## Known limitations
- FY26 capacity (37.9 MTPA) is unconfirmed; the company release states 35.9 MTPA.
- Per-tonne figures divide consolidated revenue and EBITDA by saleable steel sales: indicative only.
- Not included: share price history, commodity prices (iron ore, coking coal, steel), segment and export revenue, current assets and liabilities.
- Some rows are not yet tied to annual reports (see page 5).

## Next
Tie the remaining rows, add quarterly results and monthly steel, ore and coal prices, and test how price spreads drive EBITDA per tonne.

## License
Code: MIT (see `LICENSE`). Company figures belong to their original publishers; sources are listed in `Source_URL`.

## Author
Abhishek Dubey
