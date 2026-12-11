import pandas as pd

df = pd.read_csv("healthcare_clean.csv", parse_dates=["Date of Admission", "Discharge Date"])

print("=== HEADLINE HOSPITAL KPIs ===")
print(f"Total Admissions:   {len(df):,}")
print(f"Total Billing:      ${df['Billing Amount'].sum():,.2f}")
print(f"Avg Billing / Case: ${df['Billing Amount'].mean():,.2f}")
print(f"Avg Length of Stay: {df['Length of Stay (Days)'].mean():.1f} days")

print("\n=== BY MEDICAL CONDITION ===")
cond = df.groupby("Medical Condition").agg(
    Cases=("Name", "count"),
    Avg_Bill=("Billing Amount", "mean"),
    Avg_Stay=("Length of Stay (Days)", "mean")
).sort_values("Cases", ascending=False)
print(cond.round(2))

print("\n=== BY ADMISSION TYPE ===")
adm = df.groupby("Admission Type").agg(
    Cases=("Name", "count"),
    Avg_Bill=("Billing Amount", "mean"),
    Avg_Stay=("Length of Stay (Days)", "mean")
).sort_values("Cases", ascending=False)
print(adm.round(2))

print("\n=== BY INSURANCE PROVIDER ===")
ins = df.groupby("Insurance Provider").agg(
    Cases=("Name", "count"),
    Total_Bill=("Billing Amount", "sum"),
    Avg_Bill=("Billing Amount", "mean")
).sort_values("Total_Bill", ascending=False)
print(ins.round(2))

print("\n=== TEST RESULTS (%) ===")
print((df["Test Results"].value_counts(normalize=True) * 100).round(2))