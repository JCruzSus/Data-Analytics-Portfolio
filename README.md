# Data Analytics Portfolio

A collection of six end-to-end analytics projects focused on data cleaning, SQL, Python, visualization, reporting, and applied business questions.

**Author:** Jonathan Cruz-Sustaita  
**Focus:** Entry-level Data Analyst · Business Analyst · Healthcare Reimbursement Analyst

**Live portfolio:** https://jcruzsus.github.io/Data-Analytics-Portfolio/  
**GitHub repository:** https://github.com/JCruzSus/Data-Analytics-Portfolio

---

## Project directory

| # | Project | Focus | Tools |
|---|---|---|---|
| 01 | [IT Asset & Repair Operations](projects/01_it_asset_management/README.md) | Repair workflow, turnaround, workload, and operational KPIs | SQL, SQLite, Python, Pandas, Matplotlib |
| 02 | [Retail Business Performance](projects/02_retail_business_dashboard/README.md) | Sales, profit, products, regions, and customer segments | Python, Pandas, Plotly, Streamlit |
| 03 | [Employee Attrition Analysis](projects/03_employee_attrition/README.md) | Exploratory analysis and classification model evaluation | Python, Pandas, scikit-learn |
| 04 | [Austin Housing Price Analysis](projects/04_austin_housing_analysis/README.md) | Housing trends, property features, and regression | Python, Pandas, NumPy, scikit-learn |
| 05 | [Texas Maternal & Child Health Analytics](projects/05_texas_maternal_child_health/README.md) | Public health trends and population-group comparisons | SQL, Python, Excel, Plotly, Tableau |
| 06 | [Texas Medicaid vs. Medicare Payment Rate Analysis](projects/06_texas_medicaid_medicare_rate_analysis/README.md) | Payment-rate comparisons, utilization, and data quality | Tableau, Excel, SQL, Python, Pandas |

Each project folder contains its own README and the relevant analysis files. Open a project README first for its question, methods, findings, data notes, and reproduction instructions.

## Featured case studies

- [Project 05 — Texas Maternal & Child Health](https://jcruzsus.github.io/Data-Analytics-Portfolio/projects/05_texas_maternal_child_health/) · [Tableau Public dashboard](https://public.tableau.com/views/Texas_Maternal_Child_Health_Analytics/TexasMaternalandChildHealthPerformanceAnalytics)
- [Project 06 — Texas Medicaid vs. Medicare Payment Rates](https://jcruzsus.github.io/Data-Analytics-Portfolio/projects/06_texas_medicaid_medicare_rate_analysis/) · [Tableau Public dashboard](https://public.tableau.com/views/Texas_Medicaid_Payment_Analysis/TexasMedicaidPaymentAnalysis)

## Repository layout

```
.
├── index.html                 # Portfolio website homepage
├── styles.css                 # Homepage styles
├── favicon.svg                # Site icon
├── README.md                  # Project index and documentation
├── requirements.txt           # Shared Python dependencies
└── projects/
    ├── 01_it_asset_management/
    ├── 02_retail_business_dashboard/
    ├── 03_employee_attrition/
    ├── 04_austin_housing_analysis/
    ├── 05_texas_maternal_child_health/
    └── 06_texas_medicaid_medicare_rate_analysis/
```

Within each project, folders such as `data/`, `notebooks/`, `outputs/`, `sql/`, `src/`, `python/`, `tableau/`, and `visualizations/` separate inputs, analysis, deliverables, and supporting materials where applicable. Not every project uses every folder.

## Reproducing the analyses

Use Python 3.10 or newer. Install the shared dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

Then follow the run instructions in the relevant project README. Some projects use synthetic demonstration data; projects 04–06 use external or published source data as described in their documentation.

## Skills demonstrated

- SQL querying, joins, aggregation, data validation, and relational data modeling
- Python data cleaning, exploratory analysis, and reproducible workflows
- Excel-based data review and reporting
- Tableau, Plotly, Matplotlib, and dashboard storytelling
- Regression, classification, and model evaluation
- KPI design, operational analysis, and healthcare payment-rate comparison

## Data integrity and responsible use

- Projects 01–03 use synthetic demonstration datasets; they do not represent real company, customer, or employee records.
- Project 04 is an observational housing analysis. Model estimates are not current property valuations and do not establish causality.
- Project 05 uses public Texas DSHS aggregate statistics. Some 2021 values are provisional. It is not an HHSC project and contains no patient-level data.
- Project 06 uses public aggregate payment-rate and utilization information for an independent portfolio exercise. It is not HHSC internal work or an official reimbursement determination and contains no patient-level claims records.
- Missing values and source limitations are documented rather than silently filled or treated as verified facts.
