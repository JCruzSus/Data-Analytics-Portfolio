# Austin Housing Analysis — Results

Results below are transcribed from the original executed project notebook and README.

## Dataset preparation
- Original records: 15,171
- Variables: 47
- Records retained after the documented cleaning filters: 15,012

## Main findings
- Living area and home price correlation: approximately 0.612.
- Adding ZIP-code indicators improved R² from 0.488 to 0.592.
- Log-transforming home price produced the best reported R² of 0.632.

## Model comparison

| Model | R² | MAE | RMSE |
|---|---:|---:|---:|
| Housing characteristics | 0.488 | $168,732 | $322,948 |
| Characteristics + ZIP code | 0.592 | $137,389 | $288,365 |
| Log-transformed price | 0.632 | $111,841 | $274,707 |

## Interpretation
The reported models suggest that property characteristics and ZIP-code information contain useful predictive information. The log-transformed model performed best on the reported test metrics. Errors were larger for some expensive properties.

These are the results recorded in the original notebook, not a fresh rerun in this portfolio repository. Interpret the analysis as observational and predictive, not causal or as a current home valuation.
