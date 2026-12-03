# Bike Sharing Demand Analysis

## 1. Dataset Overview

The analysis uses the Capital Bikeshare dataset containing:

- Hourly dataset: 17,379 observations and 17 features.
- Daily dataset: 731 observations and 16 features.
- Observation period: January 2011 to December 2012.

The hourly dataset was primarily used for demand analysis and model development because it provides detailed information about bike rentals at an hourly level.

## 2. Data Quality Assessment

The following data quality checks were performed:

- No missing values were identified.
- No duplicate records were identified.
- Record identifiers are unique.
- Total rental counts are consistent with casual + registered rentals.
- Hour and month values fall within valid ranges.
- Weather and season categories contain expected encoded values.
- Date column was converted to datetime format.

These checks indicate that the dataset is structurally consistent and suitable for further analysis.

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

Removing these observations could eliminate important demand patterns from the dataset.

A more refined approach could identify outliers separately for different hours of the day.

## 4. Initial Conclusion

The dataset appears structurally consistent, with no missing values or duplicate records identified.

Initial quality checks indicate that the data is suitable for further analysis. Exploratory analysis was subsequently conducted to investigate hourly demand patterns and differences between working and non-working days.

## 5. Hypothesis Testing

### Research Question

Is average bike rental demand during working-day rush hours significantly higher than during non-rush hours?

### Hypotheses

**Null Hypothesis (H0):**

Mean rush-hour demand is less than or equal to mean non-rush-hour demand.

**Alternative Hypothesis (H1):**

Mean rush-hour demand is greater than mean non-rush-hour demand.

### Methodology

- Rush hours: 7–9 AM and 5–7 PM.
- Non-rush hours: Remaining hours on working days.
- Statistical test: One-sided Welch's independent samples t-test.
- Significance level: 0.05.

Welch's t-test was selected to compare the means of two independent groups without assuming equal population variances.

### Results

- Mean rush-hour demand: 396.01
- Mean non-rush-hour demand: 125.10
- T-statistic: 68.19
- P-value: Below the numerical precision displayed by the software (effectively zero at the reported precision).

### Conclusion

Reject the null hypothesis.

Working-day rush-hour demand is significantly higher than non-rush-hour demand.

### Business Implication

Proactive bike redistribution before commuting peaks may help address localized bike shortages.

### Statistical Limitation

Hourly observations from the same day may be correlated. Therefore, the independence assumption of the test may not be fully satisfied. A day-level or clustered analysis could be used for further validation.

## 6. Exploratory Data Analysis (EDA)

### 6.1 Hourly Demand Patterns

The average number of bike rentals was analysed across different hours of the day.

Key observations:

- Demand remains low during late-night and early-morning hours, particularly between 2 AM and 5 AM.
- Demand begins increasing during the early morning.
- A morning peak is observed around 8 AM.
- A second and stronger peak occurs during the evening, around 5 PM to 6 PM.
- Demand decreases during late evening hours.

### 6.2 Working Days vs Non-Working Days

Hourly rental patterns were compared between working days and non-working days.

Key observations:

- Working days exhibit prominent morning and evening demand peaks.
- Non-working days show a smoother demand distribution.
- Non-working-day demand is relatively higher during afternoon hours compared with the sharp commuting-hour pattern observed on working days.

### 6.3 Business Insights

The analysis indicates that bike rental demand varies significantly throughout the day and across day types.

Working-day demand appears strongly associated with commuting patterns, while non-working-day demand is distributed more evenly across the day.

These observations support the need for time-aware demand forecasting and proactive bike redistribution before expected peak periods.

## 7. Feature Engineering and Feature Importance

### 7.1 Feature Engineering

Feature engineering was performed to improve the representation of temporal patterns.

Cyclical encoding was applied to hour and month features using sine and cosine transformations.

This represents the circular nature of time, where hours 23 and 0, and months 12 and 1, are adjacent.

The transformations used were:

- hour_sin = sin(2 × π × hr / 24)
- hour_cos = cos(2 × π × hr / 24)
- month_sin = sin(2 × π × month / 12)
- month_cos = cos(2 × π × month / 12)

The casual and registered rental columns were excluded because their sum directly determines the target variable (cnt). Including them would introduce target leakage.

The record identifier was also removed because it does not represent a meaningful predictive feature.

### 7.2 Feature Importance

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

Feature importance indicates predictive contribution, not a causal relationship.

## 8. Natural Language Demand Prototype

A Python-based prototype was developed to allow operations managers to query expected hourly bike rental demand using natural-language questions.

### Example Queries

| Query | Predicted Demand |
|---|---:|
| Demand at 8 AM | 345 |
| Demand at 5 PM on working days | 500 |
| Demand at 10 AM on weekends | 254 |

### Methodology

The prototype:

1. Accepts a natural-language question.
2. Extracts the requested hour.
3. Identifies whether the question refers to working days or non-working days.
4. Filters historical observations based on the extracted conditions.
5. Applies the feature engineering pipeline.
6. Generates predictions using the trained Random Forest model.
7. Returns the average predicted demand.

### Limitations

Predictions are based on historical matching observations.

The prototype does not incorporate future weather forecasts, station-level inventory or real-time bike availability.

The current implementation uses rule-based question parsing rather than a large language model.

## 9. Model Comparison

Four regression algorithms were evaluated using the same chronological 80:20 train-test split.

| Model | MAE | RMSE | R2 |
|---|---:|---:|---:|
| Random Forest | 48.61 | 73.47 | 0.889 |
| Decision Tree | 55.74 | 86.72 | 0.845 |
| Gradient Boosting | 70.58 | 102.37 | 0.784 |
| Linear Regression | 121.75 | 165.63 | 0.436 |

### Evaluation Metrics

**Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted rental counts.

**Root Mean Squared Error (RMSE):** Measures prediction error while penalising larger errors more heavily.

**R-squared (R2):** Indicates the proportion of variation in the target variable explained by the model on the test set.

### Final Model Selection

Random Forest was selected because it achieved:

- Lowest MAE.
- Lowest RMSE.
- Highest R2.

It outperformed all other evaluated models on the chronological test set.

The Random Forest model achieved an MAE of approximately 48.61 rentals per hour and an R2 of 0.889.

A Dummy Regressor baseline was also evaluated, achieving an MAE of approximately 174.98. This provides a baseline comparison for the Random Forest model.

The comparison used fixed model configurations and was not an exhaustive hyperparameter search.

## 10. Fleet Capacity Estimation

### Objective

The demand prediction model estimates the number of bike rentals expected per hour. To make this output more useful for operational planning, a separate capacity estimation component was added.

### Methodology

We estimate the number of simultaneously occupied bikes using predicted hourly rentals and an assumed average trip duration.

Estimated occupied bikes:

Bikes Occupied = (Predicted Hourly Rentals × Average Trip Duration) / 60

A safety buffer is then applied to account for demand uncertainty.

Estimated Bikes Required = Ceiling(Bikes Occupied × (1 + Safety Buffer))

### Assumptions

- Average trip duration: 30 minutes.
- Safety buffer: 15%.
- Demand is assumed to be reasonably distributed throughout the hour.
- The estimate represents approximate simultaneous bike requirements, not the total fleet size.

### Example

For a predicted demand of 345 rentals per hour:

- Predicted hourly rentals: 345.
- Average trip duration: 30 minutes.
- Estimated occupied bikes: 173.
- Safety buffer: 15%.
- Estimated bikes required: 199.

### Interpretation

The capacity estimator converts predicted rental demand into an approximate operational capacity requirement.

This can help operations managers anticipate periods of high bike utilisation and plan availability.

### Limitations

The dataset does not contain average trip duration, station-level inventory, bike availability or unmet customer demand.

Therefore, the average trip duration and safety buffer are configurable assumptions rather than values learned from the dataset.

The estimate represents an approximate simultaneous capacity requirement under the assumed average trip duration. It does not account for station-level distribution, bike turnaround times or actual fleet availability.

The estimate should not be interpreted as an exact fleet purchase recommendation.

For a more accurate fleet-sizing model, additional trip-level and station-level data would be required.

## 11. Final Business Recommendation

Based on the analysis, immediately expanding the bike fleet cannot be justified using hourly rental demand alone.

The analysis identifies significant variations in demand across hours and day types. The Random Forest model provides a way to anticipate hourly demand, while the capacity estimator offers an assumption-based approximation of simultaneous bike requirements.

The following actions are recommended:

1. Use hourly demand predictions to anticipate peak-demand periods.
2. Investigate bike shortages and excess availability at individual stations.
3. Evaluate proactive bike redistribution before expanding the fleet.
4. Collect trip-duration, station-level availability and unmet-demand data.
5. Conduct a pilot redistribution experiment and measure its impact on bike availability and customer complaints.

A fleet expansion decision should be made only after analysing actual unmet demand and existing fleet utilisation.

The current analysis provides a demand forecasting foundation, but additional operational data is required to determine the optimal fleet size.