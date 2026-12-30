from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "texas_medicaid_medicare_rates_cleaned.csv")
rates = df.dropna(subset=["Texas_Medicaid_FFS_Fee", "Medicare_Fee"]).copy()
rates["Medicaid_Pct_of_Medicare"] = rates["Texas_Medicaid_FFS_Fee"] / rates["Medicare_Fee"] * 100
rates["Fee_Difference"] = rates["Texas_Medicaid_FFS_Fee"] - rates["Medicare_Fee"]

print(f"Payment records: {len(df)}")
print(f"Distinct procedure codes: {df['Procedure_Code'].nunique()}")
print(f"Comparable fee records: {len(rates)}")
print(f"Median Medicaid-to-Medicare ratio: {rates['Medicaid_Pct_of_Medicare'].median():.2f}%")
print(f"Mean Medicaid-to-Medicare ratio: {rates['Medicaid_Pct_of_Medicare'].mean():.2f}%")
print(f"Records missing Medicaid fee: {df['Texas_Medicaid_FFS_Fee'].isna().sum()}")

plt.figure(figsize=(9, 5))
plt.hist(rates["Medicaid_Pct_of_Medicare"].dropna(), bins=18)
plt.axvline(100, linestyle="--", label="Medicaid = Medicare")
plt.title("Texas Medicaid FFS Fees as a Percentage of Medicare Fees")
plt.xlabel("Medicaid fee / Medicare fee (%)")
plt.ylabel("Number of rate records")
plt.legend()
plt.tight_layout()
plt.savefig(ROOT / "dashboard" / "payment_ratio_distribution.png", dpi=180)
plt.close()

rates.to_csv(ROOT / "data" / "rate_comparison_summary.csv", index=False)
