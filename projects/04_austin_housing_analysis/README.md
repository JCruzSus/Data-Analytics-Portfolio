# 04 — Austin Housing Price Analysis

## Business question
Which property characteristics and geographic factors are associated with Austin-area home prices, and how accurately can linear regression models predict prices?

## Dataset and preparation
The original project dataset contains 15,171 property records and 47 variables. After filtering for positive prices, living areas between 500 and 10,000 square feet, and 1–10 bedrooms and bathrooms, 15,012 properties remained for analysis.

The CSV is hosted in the original [austin_housing_analysis repository](https://github.com/JCruzSus/austin_housing_analysis). To avoid duplicating a large dataset in this portfolio repository, run the included downloader to place it in `data/austinHousingData.csv`.

## Tools
Python, Pandas, NumPy, Matplotlib, scikit-learn, Jupyter Notebook.

## Findings and model results
- Living area had a moderate positive correlation with home price (approximately **0.612**).
- Median prices generally increased with bedroom count.
- Home prices varied substantially across ZIP codes.
- Adding ZIP-code indicators improved R² from **0.488** to **0.592**.
- Log-transforming home price produced the strongest reported model, with **R² = 0.632**, **MAE = $111,841**, and **RMSE = $274,707**.

| Model | R² | MAE | RMSE |
|---|---:|---:|---:|
| Housing characteristics | 0.488 | $168,732 | $322,948 |
| Characteristics + ZIP code | 0.592 | $137,389 | $288,365 |
| Log-transformed price | 0.632 | $111,841 | $274,707 |

## Visualizations

![Price versus living area](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/price_by_living_area.png)

![Price by bedrooms](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/price_by_bedrooms.png)

![Price by ZIP code](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/price_by_zipcode.png)

![Model comparison](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/model_comparison.png)

![Actual versus predicted prices](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/actual_vs_predicted.png)

![Residual diagnostics](https://raw.githubusercontent.com/JCruzSus/austin_housing_analysis/main/austin-housing-analysis/visualizations/residuals.png)

## Reproduce locally

From this project directory:

```bash
pip install -r requirements.txt
python src/download_data.py
jupyter notebook notebooks/housing_analysis.ipynb
```

The notebook reads the CSV from `../data/austinHousingData.csv`.

## Limitations
The analysis is observational and predictive, not causal. It does not account for every factor affecting property values, including renovations, property condition, lot characteristics, and neighborhood amenities. Prediction errors were larger for some high-priced homes. The metrics are the results reported in the original notebook; they should not be interpreted as current market valuations.

## Project contents
- `notebooks/housing_analysis.ipynb` — original executed analysis notebook
- `src/download_data.py` — downloads the dataset from the original repository
- `requirements.txt` — project dependencies
- `data/README.md` — dataset download instructions

The original repository is retained at [JCruzSus/austin_housing_analysis](https://github.com/JCruzSus/austin_housing_analysis).
