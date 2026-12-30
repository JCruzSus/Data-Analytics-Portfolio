# Texas Medicaid vs. Medicare Payment Rate Analysis

**Healthcare reimbursement analytics portfolio project | Excel · SQL · Python · Pandas**

## Overview
This project analyzes Texas Medicaid fee-for-service (FFS) payment rates against Medicare non-facility payment rates using the HHSC **2025 Payment Rate Comparative Analysis** workbook. It demonstrates payment comparison, data validation, aggregate utilization review, and reporting workflows relevant to reimbursement and healthcare data analyst roles.

## Source and time periods
- Texas Medicaid FFS fee schedule rates: effective July 1, 2025.
- Medicare non-facility payment rates: effective January 1, 2025.
- Claims and beneficiary counts: Texas state fiscal year 2025.
- The source describes the comparison in connection with 42 CFR 447.203(b)(2)-(b)(5).

## Core calculations
- **Medicaid-to-Medicare ratio** = Texas Medicaid FFS fee / Medicare fee (decimal; 1.00 is the Medicare benchmark).
- **Fee difference** = Texas Medicaid FFS fee − Medicare fee.
- A ratio below 1.00 means the Medicaid fee is lower than the Medicare comparison fee for that rate record.

## Project files
- `data/texas_medicaid_medicare_rates_cleaned.csv` — cleaned source table.
- `excel/texas_medicaid_medicare_analysis.xlsx` — Excel workbook with cleaned data, QA checks, and data dictionary.
- `sql/payment_rate_analysis.sql` — comparison, utilization, and exception queries.
- `python/analyze_payment_rates.py` — reproducible pandas analysis and chart generation.
- `docs/analysis_brief.md` — methodology, findings context, and limitations.

## Data quality
The cleaned dataset retains 109 rate records and 68 distinct procedure codes. Missing values are retained rather than imputed. 23 records lack a Medicaid fee and 32 records lack paid FFS claims; some records also lack a published comparison ratio or beneficiary counts; these should be reviewed against source definitions before operational use.

## Limitations and responsible use
This is public aggregate rate and utilization data, not individual claims transactions or patient-level data. A procedure code may appear in multiple rows because of modifiers, age bands, or other rate segments. Medicaid and Medicare rate effective dates differ. This independent portfolio analysis is not HHSC internal work or an official reimbursement determination.

## Reproduce
Install `pandas` and `matplotlib`, then run:
```bash
python python/analyze_payment_rates.py
```
