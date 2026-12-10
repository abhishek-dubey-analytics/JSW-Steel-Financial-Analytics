import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # lets the script save charts without opening windows
import matplotlib.pyplot as plt

# ---------- 1. SETTINGS ----------
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(HERE, "..", "data", "fact_metrics.csv")   # one long-format table
OUT_DIR = os.path.join(HERE, "output")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------- 2. LOAD AND CHECK ----------
df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
df["Metric"] = df["Metric"].str.strip()
print("Rows loaded:", len(df))
assert len(df) > 0, "No rows loaded"
assert not df.duplicated(["Dataset", "Metric", "Financial_Year"]).any(), "Duplicates found"

# ---------- 3. PIVOT LONG -> WIDE (one row per year) ----------
fy = df[df["Financial_Year"].str.startswith("FY")]
wide = fy.pivot_table(index="Financial_Year", columns="Metric", values="Value", aggfunc="first")
col = {
    "revenue": "Revenue from operations",
    "ebitda": "Operating profit (EBITDA)",
    "dep": "Depreciation and amortisation",
    "interest": "Interest expense",
    "pbt": "Profit before tax (PBT)",
    "pat": "Net profit (consolidated PAT, before minority interest)",
    "eq_cap": "Equity share capital",
    "reserves": "Reserves",
    "borrow": "Total borrowings (short + long term combined)",
    "assets": "Total assets",
    "cfo": "Cash flow from operating activities",
    "fcf": "Free cash flow",
    "sales_mt": "Consolidated saleable steel sales",
    "crude_mt": "Consolidated crude steel production",
    "india_crude": "India crude steel production",
}
d = pd.DataFrame({k: wide[v] for k, v in col.items()})
d["norm_pat"] = wide["Memo: normalised PAT excluding exceptional items"]

# ---------- 4. CALCULATIONS ----------
d["net_worth"] = d.eq_cap + d.reserves
d["revenue_growth_pct"] = d.revenue.pct_change() * 100
d["ebitda_margin_pct"] = d.ebitda / d.revenue * 100
d["net_margin_pct"] = d.pat / d.revenue * 100
d["debt_to_equity"] = d.borrow / d.net_worth
d["interest_coverage"] = (d.ebitda - d.dep) / d.interest
d["roe_pct"] = d.pat / d.net_worth * 100
d["roce_pct"] = (d.pbt + d.interest) / (d.net_worth + d.borrow) * 100
d["asset_turnover"] = d.revenue / d.assets
d["revenue_per_tonne"] = d.revenue / d.sales_mt * 10
d["ebitda_per_tonne"] = d.ebitda / d.sales_mt * 10
d["jsw_share_india_pct"] = d.crude_mt / d.india_crude * 100
d["pat_to_ebitda"] = d.pat / d.ebitda            # profit quality
cagr = (d.revenue["FY2026"] / d.revenue["FY2022"]) ** (1 / 4) - 1
print("\nRevenue CAGR FY22-FY26: %.1f%%" % (cagr * 100))
print("FY26 normalised net margin: %.1f%%" % (d.norm_pat["FY2026"] / d.revenue["FY2026"] * 100))

summary = d[["revenue", "revenue_growth_pct", "ebitda_margin_pct", "net_margin_pct", "debt_to_equity",
             "interest_coverage", "roe_pct", "roce_pct", "asset_turnover", "revenue_per_tonne",
             "ebitda_per_tonne", "jsw_share_india_pct", "pat_to_ebitda"]].round(2)
print("\n", summary.T)
summary.to_csv(os.path.join(OUT_DIR, "python_summary.csv"))

# ---------- 5. CHARTS ----------
yrs = d.index.tolist()
def save(name): plt.tight_layout(); plt.savefig(os.path.join(OUT_DIR, name), dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(8, 4.5))                       # chart 1: revenue vs EBITDA margin
ax.bar(yrs, d.revenue / 1000, color="#9DB4D8"); ax.set_ylabel("Revenue (INR '000 crore)")
ax2 = ax.twinx(); ax2.plot(yrs, d.ebitda_margin_pct, color="#C0392B", marker="o"); ax2.set_ylabel("EBITDA margin (%)")
plt.title("JSW Steel: revenue vs EBITDA margin"); save("1_revenue_vs_margin.png")

fig, ax = plt.subplots(figsize=(8, 4.5))                       # chart 2: reported vs normalised profit
ax.bar(yrs, d.pat / 1000, color="#1F3864", label="Reported PAT")
ax.bar(["FY2026"], [d.norm_pat["FY2026"] / 1000], color="#E67E22", width=0.4, label="FY26 normalised PAT")
ax.set_ylabel("INR '000 crore"); ax.legend(); plt.title("Net profit: reported vs normalised (FY26)"); save("2_profit_quality.png")

fig, ax = plt.subplots(figsize=(8, 4.5))                       # chart 3: leverage and coverage
ax.plot(yrs, d.debt_to_equity, marker="o", color="#1F3864", label="Debt / equity (x)")
ax.plot(yrs, d.interest_coverage, marker="s", color="#C0392B", label="Interest coverage (x)")
ax.legend(); plt.title("Leverage and interest coverage"); save("3_leverage.png")

fig, ax = plt.subplots(figsize=(8, 4.5))                       # chart 4: per-tonne economics
ax.plot(yrs, d.revenue_per_tonne / 1000, marker="o", label="Revenue per tonne (INR '000)")
ax.plot(yrs, d.ebitda_per_tonne / 1000, marker="s", label="EBITDA per tonne (INR '000)")
ax.legend(); plt.title("Per-tonne economics (approx.)"); save("4_per_tonne.png")
print("\nSaved summary and 4 charts to", OUT_DIR)
