-- Load data/texas_medicaid_medicare_rates_cleaned.csv into payment_rates.
-- 1. Compare Medicaid and Medicare payment rates.
SELECT Procedure_Code, Modifier, Texas_Medicaid_Provider_Type,
       Texas_Medicaid_FFS_Fee, Medicare_Fee,
       ROUND(100.0 * Texas_Medicaid_FFS_Fee / NULLIF(Medicare_Fee, 0), 2) AS Medicaid_Pct_of_Medicare,
       ROUND(Texas_Medicaid_FFS_Fee - Medicare_Fee, 2) AS Fee_Difference
FROM payment_rates
WHERE Texas_Medicaid_FFS_Fee IS NOT NULL AND Medicare_Fee IS NOT NULL
ORDER BY Medicaid_Pct_of_Medicare;

-- 2. Identify Medicaid fees below Medicare comparison fees.
SELECT Procedure_Code, Modifier, Texas_Medicaid_FFS_Fee, Medicare_Fee,
       ROUND(100.0 * Texas_Medicaid_FFS_Fee / NULLIF(Medicare_Fee, 0), 2) AS Medicaid_Pct_of_Medicare
FROM payment_rates
WHERE Texas_Medicaid_FFS_Fee < Medicare_Fee
ORDER BY Medicaid_Pct_of_Medicare;

-- 3. Summarize reported aggregate utilization by provider type.
SELECT Texas_Medicaid_Provider_Type,
       SUM(Paid_FFS_Claims) AS Reported_Paid_FFS_Claims,
       SUM(FFS_Beneficiaries) AS Reported_FFS_Beneficiaries
FROM payment_rates
GROUP BY Texas_Medicaid_Provider_Type;

-- 4. Review incomplete records; do not impute missing source values.
SELECT Procedure_Code, Modifier, Texas_Medicaid_FFS_Fee, Medicare_Fee,
       Medicaid_to_Medicare_Ratio_Published, Paid_FFS_Claims, FFS_Beneficiaries
FROM payment_rates
WHERE Texas_Medicaid_FFS_Fee IS NULL
   OR Medicaid_to_Medicare_Ratio_Published IS NULL
   OR Paid_FFS_Claims IS NULL
   OR FFS_Beneficiaries IS NULL;
