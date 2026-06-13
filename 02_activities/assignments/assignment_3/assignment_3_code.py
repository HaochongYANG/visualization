"""
Assignment 3: Data Visualization Final Project

Dataset:
City of Toronto Open Data / Toronto Public Library
Library Card Registrations
https://open.toronto.ca/dataset/library-card-registrations/

This script uses the raw CSV stored in data/tpl-card-registrations-annual-by-branch.csv.
It cleans and aggregates the data, creates the Python visualization, and exports summary
CSV files used to build the Excel visualization.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------
PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
RAW_CSV = DATA_DIR / "tpl-card-registrations-annual-by-branch.csv"

ANNUAL_SUMMARY_CSV = DATA_DIR / "annual_registration_summary.csv"
TOP10_SUMMARY_CSV = DATA_DIR / "top10_branch_codes_latest_year.csv"

PYTHON_FIGURE = PROJECT_DIR / "visualization_1_python_annual_registrations.png"
REFERENCE_TOP10_FIGURE = PROJECT_DIR / "visualization_2_excel_top_branch_codes_reference.png"

# ---------------------------------------------------------------------
# Load and clean raw data
# ---------------------------------------------------------------------
df = pd.read_csv(RAW_CSV)

# Ensure the numeric columns are stored as numbers.
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Registrations"] = pd.to_numeric(df["Registrations"], errors="coerce")

# Remove incomplete rows for the variables used in the visualizations.
df = df.dropna(subset=["Year", "BranchCode", "Registrations"]).copy()
df["Year"] = df["Year"].astype(int)
df["BranchCode"] = df["BranchCode"].astype(str).str.strip()
df["Registrations"] = df["Registrations"].astype(int)

# ---------------------------------------------------------------------
# Visualization 1 summary: annual citywide registrations
# ---------------------------------------------------------------------
annual = (
    df.groupby("Year", as_index=False)["Registrations"]
    .sum()
    .rename(columns={"Registrations": "Total_Registrations"})
    .sort_values("Year")
)

annual.to_csv(ANNUAL_SUMMARY_CSV, index=False)

# Create a line chart in Python.
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=180)
ax.plot(annual["Year"], annual["Total_Registrations"], marker="o", linewidth=2)

ax.set_title("Annual Toronto Public Library Card Registrations", fontsize=14, pad=12)
ax.set_xlabel("Year")
ax.set_ylabel("Total registrations")
ax.set_xticks(annual["Year"])
ax.tick_params(axis="x", rotation=45)
ax.grid(True, axis="y", linestyle="--", linewidth=0.6, alpha=0.7)

# Annotate two values so the message is not communicated only by line position.
lowest = annual.loc[annual["Total_Registrations"].idxmin()]
latest = annual.iloc[-1]

ax.annotate(
    f"Lowest: {int(lowest['Total_Registrations']):,}",
    xy=(lowest["Year"], lowest["Total_Registrations"]),
    xytext=(lowest["Year"] + 0.2, lowest["Total_Registrations"] + 30000),
    arrowprops=dict(arrowstyle="->", linewidth=0.8),
    fontsize=9,
)

ax.annotate(
    f"{int(latest['Year'])}: {int(latest['Total_Registrations']):,}",
    xy=(latest["Year"], latest["Total_Registrations"]),
    xytext=(latest["Year"] - 2.5, latest["Total_Registrations"] - 35000),
    arrowprops=dict(arrowstyle="->", linewidth=0.8),
    fontsize=9,
)

fig.text(
    0.01,
    0.01,
    "Source: City of Toronto Open Data / Toronto Public Library, Library Card Registrations",
    fontsize=8,
)

fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig(PYTHON_FIGURE, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------
# Visualization 2 data: top branch codes in the latest year
# ---------------------------------------------------------------------
latest_year = int(df["Year"].max())
top10 = (
    df[df["Year"] == latest_year]
    .sort_values("Registrations", ascending=False)
    .head(10)
    .loc[:, ["Year", "BranchCode", "Registrations"]]
    .copy()
)
top10.insert(0, "Rank", range(1, len(top10) + 1))
top10.to_csv(TOP10_SUMMARY_CSV, index=False)

# This reference PNG is not the official second visualization. The official
# second visualization is the Excel workbook chart in excel_top_branch_codes_chart.xlsx.
# This reference chart is included only to make the data transformation easy to inspect.
top10_plot = top10.sort_values("Registrations", ascending=True)
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=180)
ax.barh(top10_plot["BranchCode"], top10_plot["Registrations"])
ax.set_title(f"Top Branch Codes by Library Card Registrations ({latest_year})", fontsize=14, pad=12)
ax.set_xlabel("Registrations")
ax.set_ylabel("Branch code")
ax.grid(True, axis="x", linestyle="--", linewidth=0.6, alpha=0.7)

for i, (_, row) in enumerate(top10_plot.iterrows()):
    ax.text(row["Registrations"] + top10["Registrations"].max() * 0.01, i, f"{int(row['Registrations']):,}", va="center", fontsize=8)

fig.text(
    0.01,
    0.01,
    "Source: City of Toronto Open Data / Toronto Public Library, Library Card Registrations",
    fontsize=8,
)
fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig(REFERENCE_TOP10_FIGURE, bbox_inches="tight")
plt.close(fig)

print("Finished generating Assignment 3 outputs.")
print(f"Python visualization saved to: {PYTHON_FIGURE}")
print(f"Annual summary saved to: {ANNUAL_SUMMARY_CSV}")
print(f"Top-10 summary saved to: {TOP10_SUMMARY_CSV}")
