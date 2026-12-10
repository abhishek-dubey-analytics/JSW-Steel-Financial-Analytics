-- MySQL 8.0+
CREATE DATABASE IF NOT EXISTS jsw_steel_project;
USE jsw_steel_project;

CREATE TABLE fact_metrics (
  Company             VARCHAR(60),
  Dataset             VARCHAR(40),
  Metric              VARCHAR(200),
  Financial_Year      VARCHAR(8),
  `Value`             DECIMAL(18,4),
  Unit                VARCHAR(40),
  Basis               VARCHAR(30),
  Data_Type           VARCHAR(60),
  Source_URL          TEXT,
  Verification_Status TEXT,
  Notes               TEXT
);

-- Load data/fact_metrics.csv (or fact_metrics_public.csv) with MySQL Workbench Table Data Import Wizard:
-- one import, "Use existing table". Do not import several files into the same table with "Truncate table before import" ticked: each import empties the table first.


SELECT Dataset, COUNT(*) As n FROM fact_metrics GROUP BY Dataset ORDER BY Dataset; 
SELECT Dataset, Metric, Financial_Year, COUNT(*) FROM fact_metrics GROUP BY Dataset, Metric, Financial_Year HAVING COUNT(*) > 1;  
SELECT DISTINCT Metric FROM fact_metrics WHERE Metric <> TRIM(Metric); 
SELECT Financial_Year, `Value` FROM fact_metrics WHERE METRIC = 'Revenue from operations' ORDER BY Financial_Year; 
SELECT Financial_Year, `Value` FROM fact_metrics WHERE Metric = 'Consolidated crude steel production' ORDER BY Financial_Year;

SELECT * FROM fact_metrics;

USE JSW_Steel_Project;

CREATE OR REPLACE VIEW v_annual AS 
SELECT
Financial_Year,
MAX(CASE WHEN Metric= 'Revenue from operations' THEN `Value` END) AS revenue,
MAX(CASE WHEN Metric= 'Operating profit (EBITDA)' THEN `Value` END) AS ebitda,
MAX(CASE WHEN Metric= 'Depreciation and amortisation' THEN `Value` END) AS depreciation,
MAX(CASE WHEN Metric= 'Interest expense' THEN `Value` END) AS interest,
MAX(CASE WHEN Metric= 'Profit before tax (PBT)' THEN `Value` END) AS pbt,
MAX(CASE WHEN Metric='Net profit (consolidated PAT, before minority interest)' THEN `Value` END) AS pat,
MAX(CASE WHEN Metric='Equity share capital' THEN `Value` END) AS equity_capital,
MAX(CASE WHEN Metric='Reserves' THEN `Value` END) AS reserves,
MAX(CASE WHEN Metric='Total borrowings (short + long term combined)' THEN `Value` END) AS borrowings,
MAX(CASE WHEN Metric='Total assets' THEN `Value` END) AS total_assets,
MAX(CASE WHEN Metric='Cash flow from operating activities' THEN `Value` END) AS cfo,
MAX(CASE WHEN Metric='Free cash flow' THEN `Value` END) AS fcf,
MAX(CASE WHEN Metric='Consolidated saleable steel sales' THEN `Value` END) AS sales_mt
FROM fact_metrics
WHERE Financial_Year LIKE 'FY%'
GROUP BY Financial_Year;

SELECT * FROM v_annual ORDER BY Financial_Year;

SELECT 
Financial_Year,
revenue,
ROUND(100*(revenue / LAG (revenue) OVER (ORDER BY Financial_Year) - 1), 1) AS revenue_growth_pct,
ROUND(100*ebitda/revenue, 1) AS ebitda_margin_pct,
ROUND(100*pat/revenue, 1) AS net_margin_pct
FROM v_annual
ORDER BY Financial_Year;

SELECT
Financial_Year,
ROUND(borrowings / (equity_capital + reserves), 2) AS debt_to_equity,
ROUND((ebitda - depreciation) / interest, 2) AS interest_coverage,
ROUND(100*pat / (equity_capital + reserves), 1) AS roe_pct,
ROUND(100*(pbt + interest) / (equity_capital + reserves + borrowings), 1) AS roce_pct
FROM v_annual
ORDER BY Financial_Year;

SELECT 
Financial_Year,
ROUND(revenue / sales_mt * 10) AS revenue_per_tonne_inr,
ROUND(ebitda / sales_mt *10) AS ebitda_per_tonne_inr
FROM v_annual
ORDER BY Financial_Year;

TRUNCATE TABLE fact_metrics;


SELECT COUNT(*)
FROM fact_metrics;


USE jsw_steel_project;
-- Expect 249 rows (full file): Balance_Sheet 71, Cash_Flow 50, Operational 24, Profit_Loss 83, Steel_Industry 21
-- Expect 179 rows (public file): Balance_Sheet 21, Cash_Flow 50, Operational 19, Profit_Loss 68, Steel_Industry 21
SELECT Dataset, COUNT(*) AS n FROM fact_metrics GROUP BY Dataset ORDER BY Dataset;
-- Expect no rows
SELECT Dataset, Metric, Financial_Year, COUNT(*) FROM fact_metrics
GROUP BY Dataset, Metric, Financial_Year HAVING COUNT(*) > 1;
-- Expect no rows
SELECT DISTINCT Metric FROM fact_metrics WHERE Metric <> TRIM(Metric);
