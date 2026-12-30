from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "texas_medicaid_medicare_rates_cleaned.csv")

# Retain all source rows and missing values for transparent quality review.
df["Medicaid_to_Medicare_Ratio_Calculated"] = (
    df["Texas_Medicaid_FFS_Fee"] / df["Medicare_Fee"].replace(0, pd.NA)
)
df["Fee_Difference_Calculated"] = (
    df["Texas_Medicaid_FFS_Fee"] - df["Medicare_Fee"]
)

print(f"Payment records: {len(df)}")
print(f"Distinct procedure codes: {df['Procedure_Code'].nunique()}")
print(f"Records missing Medicaid fee: {df['Texas_Medicaid_FFS_Fee'].isna().sum()}")
print(f"Records missing paid FFS claims: {df['Paid_FFS_Claims'].isna().sum()}")
print(f"Records missing beneficiary counts: {df['FFS_Beneficiaries'].isna().sum()}")

# Create the Tableau-ready summary while preserving all 109 rows and nulls.
summary_columns = [
    "Procedure_Code", "Modifier", "Texas_Medicaid_Provider_Type",
    "Geographical_Location", "Texas_Medicaid_FFS_Fee", "Medicare_Fee",
    "Medicaid_to_Medicare_Ratio_Published",
    "Fee_Difference_Medicaid_minus_Medicare", "Paid_FFS_Claims",
    "FFS_Beneficiaries",
]
df[summary_columns].to_csv(ROOT / "data" / "rate_comparison_summary.csv", index=False)

# Ratio is decimal; 1.00 is the Medicare benchmark used in Tableau.
ratios = df["Medicaid_to_Medicare_Ratio_Published"].dropna()
output_dir = ROOT / "outputs"
output_dir.mkdir(exist_ok=True)
plt.figure(figsize=(9, 5))
plt.hist(ratios, bins=18)
plt.axvline(1.00, linestyle="--", label="Medicaid = Medicare (1.00)")
plt.title("Texas Medicaid-to-Medicare Payment Rate Ratios")
plt.xlabel("Medicaid fee / Medicare fee (decimal)")
plt.ylabel("Number of rate records")
plt.legend()
plt.tight_layout()
plt.savefig(output_dir / "payment_ratio_distribution.png", dpi=180)
plt.close()
