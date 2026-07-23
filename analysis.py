"""
Transaction Data Assignment — Tasks 3 & 4 (Pandas + Seaborn)
==============================================================
Task 3: Bell curve, box plot, and statistical summary for load amount
Task 4: Monthly cohort view of active DEBIT users

Run: python analysis.py
Requires: pandas, numpy, scipy, seaborn, matplotlib
"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv("transactions_clean.csv", parse_dates=["Transaction_Time"])
df["Transaction_Amt"] = df["Transaction_Amt"].astype(int)


# ---------------------------------------------------------------
# Task 3. Bell curve + box plot + statistical summary
# "load amount" = money credited into the account (CREDIT txns)
# ---------------------------------------------------------------
load = df.loc[df["Transaction_Type"] == "CREDIT", "Transaction_Amt"]

summary = {
    "count": load.count(),
    "mean": load.mean(),
    "median": load.median(),
    "std_dev": load.std(),
    "variance": load.var(),
    "min": load.min(),
    "max": load.max(),
    "Q1_25pct": load.quantile(0.25),
    "Q3_75pct": load.quantile(0.75),
    "IQR": load.quantile(0.75) - load.quantile(0.25),
    "skewness": stats.skew(load),
    "kurtosis": stats.kurtosis(load),
}
print("Q3 — Load amount statistical summary:")
for k, v in summary.items():
    print(f"  {k}: {v:,.2f}" if isinstance(v, float) else f"  {k}: {v}")

shapiro_stat, shapiro_p = stats.shapiro(load)
print(f"  Shapiro-Wilk normality test: stat={shapiro_stat:.4f}, p={shapiro_p:.4f}")
print("  -> Approximately normal" if shapiro_p > 0.05 else "  -> Deviates from a normal/bell curve (p<0.05)")

sns.set_style("whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

sns.histplot(load, bins=20, kde=True, color="#4C72B0", ax=axes[0])
axes[0].set_title("Distribution of Load Amount (Bell Curve)")
axes[0].set_xlabel("Load Amount (₹)")
axes[0].set_ylabel("Frequency")

sns.boxplot(y=load, color="#55A868", ax=axes[1], width=0.35)
axes[1].set_title("Box Plot — Load Amount")
axes[1].set_ylabel("Load Amount (₹)")

plt.tight_layout()
plt.savefig("q3_seaborn_plots.png", dpi=160)
print("  Saved chart -> q3_seaborn_plots.png\n")


# ---------------------------------------------------------------
# Task 4. Monthly cohort view of active DEBIT users
# cohort_month = calendar month of a user's first-ever debit
# ---------------------------------------------------------------
debit = df[df["Transaction_Type"] == "DEBIT"].copy()
debit["txn_month"] = debit["Transaction_Time"].dt.to_period("M")

first_month = (
    debit.groupby("User_Id")["txn_month"].min().reset_index()
    .rename(columns={"txn_month": "cohort_month"})
)
debit = debit.merge(first_month, on="User_Id")

active = (
    debit.groupby(["cohort_month", "txn_month"])["User_Id"]
    .nunique()
    .reset_index(name="active_users")
)
cohort_table = (
    active.pivot(index="cohort_month", columns="txn_month", values="active_users")
    .fillna(0)
    .astype(int)
)
print("Q4 — Monthly cohort table (rows = cohort, cols = active month):")
print(cohort_table)
cohort_table.to_csv("q4_cohort_table.csv")
