
# Bike Sharing Demand Analysis

## 1. Dataset Overview

The analysis uses the Capital Bikeshare dataset containing:

- Hourly dataset: 17,379 observations and 17 features.
- Daily dataset: 731 observations and 16 features.
- Observation period: January 2011 to December 2012.

## 2. Data Quality Assessment

- No missing values were identified.
- No duplicate records were identified.
- Record identifiers are unique.
- Total rental counts are consistent with casual + registered rentals.
- Hour and month values fall within valid ranges.
- Weather and season categories contain expected encoded values.
- Date column was converted to datetime format.

## 3. Outlier Analysis

The IQR method was applied to hourly rental counts.

- Q1: 40
- Q3: 281
- IQR: 241
- Lower bound: -321.5
- Upper bound: 642.5
- Potential outliers: 505

Most high-demand observations occurred during commuting hours.

These observations were retained because they may represent genuine demand peaks rather than incorrect data.

## 4. Initial Conclusion

The dataset appears structurally consistent.

Further exploratory analysis is required to understand hourly, seasonal, weather-related and working-day demand patterns.

## 5. Hypothesis Testing

### Research Question
Is average bike rental demand during working-day rush hours significantly higher than during non-rush hours?

### Hypotheses

H0: Mean rush-hour demand is less than or equal to mean non-rush-hour demand.

H1: Mean rush-hour demand is greater than mean non-rush-hour demand.

### Methodology

- Rush hours: 7–9 AM and 5–7 PM.
- Non-rush hours: Remaining hours on working days.
- Statistical test: One-sided Welch's independent samples t-test.
- Significance level: 0.05.

### Results

- Mean rush-hour demand: 396.01
- Mean non-rush-hour demand: 125.10
- T-statistic: 68.19
- P-value: Extremely small (displayed as 0.0).

### Conclusion

Reject the null hypothesis.

Working-day rush-hour demand is significantly higher than non-rush-hour demand.

### Business Implication

Proactive bike redistribution before commuting peaks may help address localized bike shortages.

## 7. Feature Importance

The Random Forest model identified the following important features:

1. Hour: 38.69%
2. Hour sine: 15.78%
3. Feeling temperature: 8.63%
4. Temperature: 7.88%
5. Year: 7.02%
6. Hour cosine: 6.65%
7. Working day: 6.19%

### Interpretation

Time-related features dominate model predictions.

Hour, hour_sin and hour_cos collectively account for approximately 61.1% of feature importance.

Temperature and feeling temperature also contribute to demand prediction.

This suggests that demand forecasting should prioritize temporal patterns while considering weather and calendar conditions.

## 8. Natural Language Demand Prototype

A Python-based prototype was developed to allow operations managers
to query expected hourly bike rental demand using natural-language
questions.

### Example Queries

| Query | Predicted Demand |
|---|---:|
| Demand at 8 AM | 345 |
| Demand at 5 PM on working days | 500 |
| Demand at 10 AM on weekends | 254 |

The prototype extracts the requested hour and day type,
generates predictions using the trained Random Forest model,
and returns the average predicted demand.

### Limitations

Predictions are based on historical matching observations.
The prototype does not incorporate future weather forecasts,
station-level inventory or real-time bike availability.

## 9. Model Comparison

Four regression algorithms were evaluated using the same chronological 80:20 train-test split.

| Model | MAE | RMSE | R2 |
|---|---:|---:|---:|
| Random Forest | 48.61 | 73.47 | 0.889 |
| Decision Tree | 55.74 | 86.72 | 0.845 |
| Gradient Boosting | 70.58 | 102.37 | 0.784 |
| Linear Regression | 121.75 | 165.63 | 0.436 |

### Final Model Selection

Random Forest was selected because it achieved:
- Lowest MAE
- Lowest RMSE
- Highest R2

It outperformed all other evaluated models on the chronological test set.

The comparison used fixed model configurations and was not an exhaustive hyperparameter search.