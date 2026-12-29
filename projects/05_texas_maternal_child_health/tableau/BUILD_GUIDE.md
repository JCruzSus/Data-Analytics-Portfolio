# Tableau build guide

Connect Tableau Desktop/Public to `tableau_ready_dataset.csv`. Each row is one indicator × year × population group.

1. **Trend over time:** Columns = year; Rows = value; Color = population_group; filter = indicator_name (single-value dropdown); line chart with points.
2. **2021 comparison:** Filter year to 2021; Columns = population_group; Rows = value; filter = indicator_name. Distinguish Texas statewide aggregate from the four race/ethnicity groups.
3. **Change since 2012:** Use a FIXED LOD calculation to compare the 2021 and 2012 values by indicator and group.

```text
{ FIXED [indicator_code], [population_group] :
  MAX(IF [year]=2021 THEN [value] END) }
-
{ FIXED [indicator_code], [population_group] :
  MAX(IF [year]=2012 THEN [value] END) }
```

Show unit, source table, year, and provisional flag in tooltips. Do not sum rates or percentages or compare raw values across indicators with different denominators. Group differences are descriptive and unadjusted.

The included interactive preview is Plotly; this guide specifies a Tableau recreation and is not a Tableau workbook.
