import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

os.makedirs("charts", exist_ok=True)
sns.set_theme(style="white")
k_fmt = FuncFormatter(lambda x, pos: f"${x/1000:,.0f}K")

df = pd.read_csv("healthcare_clean.csv", parse_dates=["Date of Admission", "Discharge Date"])

# 1. Lollipop Chart: Admissions by Medical Condition
cond = df["Medical Condition"].value_counts().sort_values()

plt.figure(figsize=(9, 5))
plt.hlines(y=cond.index, xmin=0, xmax=cond.values, color="#008080", linewidth=3)
plt.scatter(cond.values, cond.index, color="#1B365D", s=120, zorder=3)
for i, v in enumerate(cond.values):
    plt.text(v + 25, i, f"{v:,}", va="center", fontsize=10, fontweight="bold", color="#1B365D")
plt.xlim(0, cond.values.max() * 1.15)
plt.title("Patient Admissions by Medical Condition (n = 10,000)", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Number of Admissions")
sns.despine(left=True, bottom=True)
plt.tight_layout()
plt.savefig("charts/01_admissions_lollipop.png", dpi=300)
plt.close()

# 2. Donut Chart: Lab Test Results Breakdown
counts = df["Test Results"].value_counts()
donut_colors = ["#E05A47", "#F6AD55", "#2B6CB0"]

plt.figure(figsize=(7, 6))
plt.pie(
    counts.values,
    labels=counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=donut_colors,
    pctdistance=0.78,
    wedgeprops=dict(width=0.42, edgecolor="white", linewidth=3),
    textprops=dict(fontsize=11, fontweight="bold")
)
plt.text(0, 0, f"{len(df):,}\nLab Tests", ha="center", va="center", fontsize=13, fontweight="bold", color="#1B365D")
plt.title("Diagnostic Test Result Breakdown", fontsize=14, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig("charts/02_test_results_donut.png", dpi=300)
plt.close()

# 3. Heatmap: Avg Length of Stay (Condition x Age Group)
age_order = ["Pediatric (<18)", "Young Adult (18-35)", "Middle Age (36-55)", "Senior (56+)"]
df["Age Group"] = pd.Categorical(df["Age Group"], categories=age_order, ordered=True)
stay_pivot = df.pivot_table(
    index="Medical Condition",
    columns="Age Group",
    values="Length of Stay (Days)",
    aggfunc="mean",
    observed=False
)

plt.figure(figsize=(9, 5))
sns.heatmap(stay_pivot, annot=True, fmt=".1f", cmap="YlGnBu", linewidths=1.5, linecolor="white", cbar_kws={"label": "Avg Stay (Days)"})
plt.title("Average Length of Stay (Days) by Condition & Age Group", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Age Group")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/03_stay_heatmap.png", dpi=300)
plt.close()

# 4. Violin Plot: Billing Distribution by Admission Type
plt.figure(figsize=(8, 5))
sns.violinplot(
    data=df,
    x="Admission Type",
    y="Billing Amount",
    hue="Admission Type",
    palette=["#1B365D", "#008080", "#E05A47"],
    inner="quartile",
    legend=False
)
plt.gca().yaxis.set_major_formatter(k_fmt)
plt.title("Billing Amount Distribution by Admission Type", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Admission Type")
plt.ylabel("Billing Amount (USD)")
sns.despine()
plt.tight_layout()
plt.savefig("charts/04_billing_violin.png", dpi=300)
plt.close()

print("All 4 upgraded healthcare charts saved!")
