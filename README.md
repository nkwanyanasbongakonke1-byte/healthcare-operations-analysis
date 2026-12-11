# Healthcare Operations & Patient Billing Analysis (Python)

An end-to-end healthcare operations analysis examining **10,000 hospital admissions** (`2018-10-30` to `2023-10-30`) to evaluate patient volume by condition, diagnostic test result distribution, length-of-stay patterns across age groups and admission types, and billing distribution.

---

## Executive Summary & Key KPIs

| Metric | Value |
| :--- | :--- |
| **Total Admissions** | 10,000 |
| **Date Range** | 2018-10-30 to 2023-10-30 |
| **Total Billing** | $255,168,067.78 |
| **Average Billing / Case** | $25,516.81 |
| **Average Length of Stay** | 15.6 days |

### Key Findings
- **Balanced Condition Volume:** Admissions are evenly distributed across all 6 tracked conditions — **Asthma (1,708)**, **Cancer (1,703)**, **Hypertension (1,688)**, **Arthritis (1,650)**, **Obesity (1,628)**, and **Diabetes (1,623)** — with Cancer carrying the highest average billing among top-volume conditions (**$25,539.10**).
- **High Abnormal & Inconclusive Lab Share:** Only **32.67%** of diagnostic test results came back Normal, while **34.56%** were Abnormal and **32.77%** were Inconclusive, highlighting a clear follow-up and diagnostic review workload.
- **Consistent Cost & Stay Across Payers/Tracks:** Medicare accounted for **1,925 cases** (**$48,129,774.83** total, **$25,002.48** average billing), closely tracking the overall **$25,516.81** case average.

---

## Visual Insights

### 1. Patient Admissions by Medical Condition (Lollipop Chart)
<img src="charts/01_admissions_lollipop.png" width="750">

### 2. Diagnostic Test Results Breakdown (Donut Chart)
<img src="charts/02_test_results_donut.png" width="750">

### 3. Average Length of Stay by Age Group & Admission Type (Heatmap)
<img src="charts/03_stay_heatmap.png" width="750">

### 4. Billing Amount Distribution by Admission Type (Violin Plot)
<img src="charts/04_billing_violin.png" width="750">

---

## Project Structure

- `01_inspect_and_clean.py` — Validates data integrity (0 duplicates, 0 negative bills), standardizes patient names, parses admission/discharge dates, and engineers `Length of Stay (Days)` and `Age Group` (`healthcare_clean.csv`).
- `02_kpi_summary.py` — Prints headline hospital KPIs and breakdowns by medical condition, insurance provider, and test results.
- `03_visualizations.py` — Generates all 4 executive charts inside `charts/`.
- `requirements.txt` — Python dependencies (`pandas`, `matplotlib`, `seaborn`).

---

## Tools Used
- **Python** (`pandas`, `matplotlib`, `seaborn`)
- **VS Code**