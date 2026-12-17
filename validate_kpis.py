"""Recompute dashboard KPIs and chart from a compatible original Walmart CSV."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv(sys.argv[1])
df["Date"] = pd.to_datetime(df.Date, format="%d-%m-%Y", errors="raise")
for col in ["Store", "Weekly_Sales", "Holiday_Flag"]:
    df[col] = pd.to_numeric(df[col], errors="raise")
assert not df[["Store", "Date", "Weekly_Sales", "Holiday_Flag"]].isna().any().any()
assert not df.duplicated(["Store", "Date"]).any(), "Duplicate store-week records"
assert df.Holiday_Flag.isin([0, 1]).all()
stores = df.groupby("Store").Weekly_Sales.sum().sort_values(ascending=False)
weeks = df.groupby("Date").Weekly_Sales.sum().sort_index()
holiday = df.groupby("Holiday_Flag").Weekly_Sales.mean()
lift = 100 * (holiday[1] / holiday[0] - 1)
print(f"Rows: {len(df):,}; stores: {len(stores)}; total sales: {df.Weekly_Sales.sum():,.2f}")
print(f"Top store: {stores.index[0]}; peak week: {weeks.idxmax():%Y-%m-%d}; holiday difference: {lift:.2f}%")
fig, ax = plt.subplots(1, 2, figsize=(12, 4.8), facecolor="#f3f6f9")
fig.suptitle("WALMART  |  STORE & HOLIDAY PERFORMANCE", x=.07, ha="left", fontsize=17, weight="bold", color="#15324d")
for a in ax:
    a.spines[["top", "right", "left"]].set_visible(False)
    a.grid(axis="y", alpha=.18)
    a.set_axisbelow(True)
top = stores.head(8).sort_values()
ax[0].barh([f"Store {x}" for x in top.index], top/1e6, color=["#7295b6"]*7+["#0068b6"])
ax[0].set_title("Top eight stores by total sales", loc="left", weight="bold")
ax[0].set_xlabel("Sales (million dataset units)")
bars=ax[1].bar(["Non-holiday","Holiday"], [holiday[0]/1e6,holiday[1]/1e6], color=["#94a9bb","#0068b6"],width=.55)
ax[1].bar_label(bars, fmt="%.3fM", padding=5)
ax[1].set_title(f"Holiday weeks averaged {lift:.1f}% more", loc="left", weight="bold")
ax[1].set_ylabel("Average sales/store-week (million)")
ax[1].set_ylim(0,1.35*max(holiday)/1e6)
fig.tight_layout(rect=[0,.03,1,.88],w_pad=3)
fig.savefig("dashboard_evidence.png", dpi=140, bbox_inches="tight",facecolor=fig.get_facecolor())
