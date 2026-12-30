# Texas Medicaid vs. Medicare Payment Rate Analysis

**Healthcare reimbursement analytics portfolio project | Tableau · Excel · SQL · Python · Pandas**

[Open the live case study](https://jcruzsus.github.io/Data-Analytics-Portfolio/projects/06_texas_medicaid_medicare_rate_analysis/) · [Open the Tableau Public dashboard](https://public.tableau.com/views/Texas_Medicaid_Payment_Analysis/TexasMedicaidPaymentAnalysis)

## Overview

This project compares Texas Medicaid fee-for-service (FFS) payment rates with Medicare non-facility payment rates using the HHSC **2025 Payment Rate Comparative Analysis** workbook. It demonstrates payment comparison, data validation, aggregate utilization review, and reporting workflows relevant to reimbursement and healthcare data analyst roles.

## Source and time periods

- Texas Medicaid FFS fee schedule rates: effective July 1, 2025.
- Medicare non-facility payment rates: effective January 1, 2025.
- Claims and beneficiary counts: Texas state fiscal year 2025.
- The source describes the comparison in connection with 42 CFR 447.203(b)(2)–(b)(5).

## Core calculations

- **Medicaid-to-Medicare ratio** = Texas Medicaid FFS fee / Medicare fee. A value of 1.00 is the Medicare benchmark.
- **Fee difference** = Texas Medicaid FFS fee − Medicare fee.
- A ratio below 1.00 means the Medicaid fee is lower for that rate record.

## Key data-quality observations

- 109 rate records across 68 distinct procedure codes.
- 23 records have a missing Medicaid FFS fee.
- 32 records have missing paid FFS claims.
- Missing values are retained; they are not imputed.
- A procedure code can appear in multiple rows because of modifiers, age bands, or other rate segments.

## Repository contents

| Path | Contents |
|---|---|
| `data/texas_medicaid_medicare_rates_cleaned.csv` | Cleaned comparison dataset |
| `data/rate_comparison_summary.csv` | Summary of rate-level comparisons |
| `data/texas_medicaid_medicare_analysis.xlsx` | Excel analysis workbook |
| `sql/payment_rate_analysis.sql` | SQL comparison, utilization, and exception queries |
| `python/analyze_payment_rates.py` | Python analysis script |
| `docs/analysis_brief.md` | Methodology, findings context, and limitations |
| `Texas_Medicaid_Payment_Analysis.twbx` | Tableau packaged workbook |
| `Texas_Medicaid_Payment_Analysis_Dashboard.png` | Dashboard screenshot |

## Interpretation

Among the 86 rate records with a published Medicaid-to-Medicare ratio, 76 were below 1.00 and 10 were above 1.00. The median published ratio was approximately 0.674. These are **rate-record** comparisons, not counts of unique procedure codes; repeated procedure codes can occur across modifiers and rate segments.

The largest individual rate-segment paid-claims count in the extract was 67,038 for procedure code 99213. This is a row-level count, not a sum across every row for that procedure code.

## Reproduce

From this project directory, install the required packages and run:

```bash
python -m pip install pandas matplotlib
python python/analyze_payment_rates.py
```

The source workbook, cleaned dataset, and analysis outputs should be reviewed together when reproducing the analysis. See [analysis_brief.md](docs/analysis_brief.md) for additional details.

## Limitations and responsible use

This is public aggregate rate and utilization data, not individual claims transactions or patient-level data. Medicaid and Medicare rate effective dates differ. Published rates and utilization counts may have different reporting rules and should not be treated as directly interchangeable without reviewing source definitions. This independent portfolio analysis is not HHSC internal work, an official reimbursement determination, or a substitute for current fee-schedule verification.
