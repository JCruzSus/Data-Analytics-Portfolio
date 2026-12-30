# Data Analytics Portfolio

End-to-end portfolio case studies demonstrating SQL, Python, data visualization, business analytics, and machine learning.

**Author:** Jonathan Cruz-Sustaita  
**Career focus:** Entry-level Data Analyst / Business Analyst / Healthcare Reimbursement Analyst

## Projects

| Project | Business question | Tools |
|---|---|---|
| [01 — IT Asset & Repair Operations](projects/01_it_asset_management/README.md) | How can a repair operation monitor intake, turnaround, cost, and technician workload? | SQL, SQLite, Python, Pandas, Matplotlib |
| [02 — Retail Business Performance](projects/02_retail_business_dashboard/README.md) | Which regions, products, and customer segments drive sales and profit? | Python, Pandas, Plotly, Streamlit, Matplotlib |
| [03 — Employee Attrition Analysis & Prediction](projects/03_employee_attrition/README.md) | What patterns are associated with attrition, and how do classifiers perform? | Python, Pandas, scikit-learn |
| [04 — Austin Housing Price Analysis](projects/04_austin_housing_analysis/README.md) | How do property characteristics and location relate to home prices, and how well can regression models predict them? | Python, Pandas, NumPy, Matplotlib, scikit-learn |
| [05 — Texas Maternal & Child Health Analytics](projects/05_texas_maternal_child_health/README.md) | What do published Texas maternal and infant health indicators show about long-term trends and group differences? | SQL, SQLite, Python, Pandas, Excel, Plotly, Tableau-ready data, SAS starter |
| [06 — Texas Medicaid vs. Medicare Payment Rate Analysis](projects/06_texas_medicaid_medicare_rate_analysis/README.md) | How do Texas Medicaid FFS fees compare with Medicare non-facility rates, and what data-quality issues require review? | Tableau, Excel, SQL, Python, Pandas, healthcare reimbursement analytics |

### Featured Project 06 — Texas Medicaid vs. Medicare Payment Rate Analysis

[Open the Tableau packaged workbook](projects/06_texas_medicaid_medicare_rate_analysis/Texas_Medicaid_Payment_Analysis.twbx)

This project compares Texas Medicaid fee-for-service rates with Medicare non-facility rates and reviews aggregate Medicaid utilization. The Tableau dashboard includes KPI cards, a payment-rate scatter plot, a Medicaid-to-Medicare ratio comparison with a 1.00 benchmark, and a Top 15 paid-claims chart.

**Dataset scope:** 109 rate records across 68 unique procedure codes; 23 records have missing Texas Medicaid fees and 32 have missing paid FFS claims. Missing values are retained rather than imputed. Medicaid and Medicare rates have different effective dates, so comparisons should be interpreted with that limitation in mind.

## Reproduce

Use Python 3.10+ and install the root `requirements.txt`. The first three projects use seeded synthetic datasets for reproducible demonstrations. The Austin housing project uses the original property dataset, downloaded from the prior [austin_housing_analysis repository](https://github.com/JCruzSus/austin_housing_analysis) with its project-specific downloader. Project 05 uses published aggregate statistics from Texas DSHS. Project 06 uses the HHSC 2025 Payment Rate Comparative Analysis workbook supplied as a public source.

Each project includes documentation and relevant source code or notebooks. Project 05 includes an interactive Plotly dashboard preview and Tableau build guide. Project 06 includes a Tableau packaged workbook, cleaned comparison dataset, Excel workbook, SQL queries, Python analysis, and methodology documentation.

## Skills demonstrated
- Relational data modeling, SQL joins, aggregations, views, and constraints
- Data cleaning, exploratory analysis, and feature engineering
- KPI design, business reporting, and data storytelling
- Regression, classification pipelines, and model evaluation
- Reproducible Python analysis and visualizations
- Payment-rate comparison, data validation, aggregate utilization analysis, and healthcare reimbursement reporting

## Data and responsible-use notes
- IT repair, retail, and employee datasets are synthetic demonstrations, not real company or employee records.
- Austin housing results are observational and predictive, not causal or current property valuations.
- The attrition model is educational only and must not be used for employment decisions.
- Project 05 uses public DSHS aggregate statistics; 2021 values are provisional. It is not an HHSC project and does not use internal HHSC data.
- Project 06 analyzes public aggregate payment-rate and utilization information. It is an independent portfolio exercise, not an official HHSC analysis or reimbursement determination. It contains no patient-level claims records.
