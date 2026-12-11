import pandas as pd

df = pd.read_csv("healthcare_dataset.csv")

raw_rows = len(df)
dups = df.duplicated().sum()
neg_billing = (df["Billing Amount"] < 0).sum()

# Clean duplicates, negative billing errors, and text casing
df = df.drop_duplicates()
df = df[df["Billing Amount"] >= 0].copy()
df["Name"] = df["Name"].str.strip().str.title()

# Parse dates and engineer operational metrics
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])
df["Length of Stay (Days)"] = (df["Discharge Date"] - df["Date of Admission"]).dt.days
df["Age Group"] = pd.cut(
    df["Age"],
    bins=[0, 17, 35, 55, 120],
    labels=["Pediatric (<18)", "Young Adult (18-35)", "Middle Age (36-55)", "Senior (56+)"]
)

df.to_csv("healthcare_clean.csv", index=False)

print(f"Raw rows:               {raw_rows:,}")
print(f"Duplicates removed:     {dups:,}")
print(f"Negative bills removed: {neg_billing:,}")
print(f"Clean rows saved:       {len(df):,}")
print(f"Date range:             {df['Date of Admission'].min().date()} to {df['Date of Admission'].max().date()}")
print(f"Avg Length of Stay:     {df['Length of Stay (Days)'].mean():.1f} days")