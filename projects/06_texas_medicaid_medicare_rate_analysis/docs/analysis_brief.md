# Analysis Brief: Texas Medicaid vs. Medicare Payment Rates

## Executive summary
This project analyzes Texas Medicaid fee-for-service payment rates relative to Medicare non-facility payment rates using the HHSC 2025 Payment Rate Comparative Analysis workbook. The cleaned table contains 109 rate records across 68 distinct procedure codes. It also includes aggregate paid FFS claims and beneficiary counts for Texas state fiscal year 2025 where reported.

## Scope and periods
- Texas Medicaid FFS fee schedule rates: effective July 1, 2025.
- Medicare non-facility payment rates: effective January 1, 2025.
- Claims and beneficiary counts: Texas state fiscal year 2025.
- The source describes the comparison in connection with 42 CFR 447.203(b)(2)-(b)(5).

## Method
Medicaid-to-Medicare ratio = Texas Medicaid FFS fee / Medicare fee (decimal; 1.00 is the Medicare benchmark). Fee difference = Texas Medicaid FFS fee − Medicare fee. A ratio below 1.00 indicates that the Medicaid fee is lower than the Medicare comparison fee for that rate record.

## Data quality
- 109 payment records retained after removing explanatory/non-data rows and stripping source footnote markers from procedure codes.
- 68 distinct procedure codes.
- 23 records have no Texas Medicaid FFS fee and therefore no calculable fee ratio.
- 32 records have no paid FFS claims count. Missing beneficiary counts are also retained where present.
- Missing values are preserved; no imputation is performed.
- For rows with both fee values, calculated ratios are compared with the published ratio in the source workbook. The cleaned dataset retains the source ratio as a decimal; the dashboard reference line is 1.00.

## Limitations
1. This is public aggregate payment-rate comparison data, not individual-level claims transactions.
2. Claims and beneficiary counts are aggregate utilization measures, not patient-level records.
3. Medicaid and Medicare fee effective dates differ (July 1, 2025 and January 1, 2025).
4. A procedure code may appear more than once because of modifiers, age bands, or other rate segments.
5. This is an independent portfolio exercise, not HHSC internal work or an official reimbursement determination.

## Skills demonstrated
Excel data cleaning and QA; Python/pandas; SQL querying; payment-rate comparison; derived metrics; data dictionary creation; analytical documentation and communication.
