
# Bike Sharing Demand Analysis

**Sigmoid Data Science Case Study**

## 1. Problem Statement

A city bike-sharing company is experiencing customer complaints about bike unavailability, while some bikes remain unused across the city.

The objective is to analyze historical bike rental data, understand demand patterns, build a machine learning model to estimate hourly rental demand, and provide actionable business recommendations.

The central question is:

**Can better demand prediction and operational planning reduce bike shortages without immediately purchasing additional bikes?**

## 2. Dataset

The project uses the Capital Bikeshare dataset containing:

- Hourly data: 17,379 observations
- Daily data: 731 observations
- Time period: January 2011 – December 2012

Important features include:

- Temporal: hour, month, weekday, season
- Weather: temperature, humidity, windspeed, weather situation
- Calendar: holiday, working day
- Target: total bike rentals (`cnt`)

## 3. Project Structure

```text
Sigmoid_Parineeta_Soni/
│
├── data/
│   └── raw/
├── notebooks/
│   └── bike_sharing_analysis.ipynb
├── src/
│   ├── data_quality.py
│   ├── feature_engineering.py
│   ├── hypothesis_testing.py
│   ├── model.py
│   └── demand_query.py
├── models/
│   └── bike_demand_model.pkl
├── reports/
│   └── findings.md
├── requirements.txt
└── README.md
```

## 4. Methodology

### Data Quality Assessment

- Checked missing values and duplicate records.
- Verified record identifiers.
- Checked logical consistency of rental counts.
- Examined feature ranges and data types.
- Identified potential outliers using the IQR method.

### Exploratory Data Analysis

Investigated:
- Hourly demand patterns.
- Working day versus non-working day demand.
- Peak commuting hours.
- Weather and seasonal effects.

### Feature Engineering

Created cyclical time features using sine and cosine transformations:

- hour_sin
- hour_cos
- month_sin
- month_cos

Excluded identifier columns and target-derived variables to prevent data leakage.

### Hypothesis Testing

Tested whether average working-day rush-hour demand is significantly higher than non-rush-hour demand using a one-sided Welch's t-test.

### Machine Learning

Implemented a Random Forest Regressor to predict hourly rental demand.

Used a chronological 80:20 train-test split.

Compared the model against a mean-prediction baseline.

### Natural Language Prototype

Developed a Python-based prototype that accepts simple natural-language questions about hourly bike demand and returns model-based estimates.

## 5. Model Performance

| Metric | Random Forest | Baseline |
|---|---:|---:|
| MAE | 48.61 | 174.98 |
| RMSE | 73.47 | 232.61 |
| R² | 0.889 | -0.113 |

The Random Forest model achieved an R² score of approximately 0.889 and reduced MAE by approximately 72.2% compared with the baseline.

## 6. Key Findings

- Bike demand exhibits strong morning and evening peaks.
- Working days show distinct commuting-related demand patterns.
- Non-working days have more distributed afternoon demand.
- Rush-hour demand is significantly higher than non-rush-hour demand.
- Time-related features are the strongest predictors in the Random Forest model.
- Weather conditions also contribute to demand prediction.

## 7. Business Recommendations

1. Use hourly demand forecasts to anticipate periods of high demand.
2. Explore proactive bike redistribution before morning and evening commuting peaks.
3. Consider different operational strategies for working days and weekends.
4. Monitor weather conditions when planning bike availability.
5. Evaluate whether redistribution can address shortages before investing in additional fleet capacity.

## 8. Limitations

- The dataset does not contain station-level inventory or bike availability.
- The model predicts rental demand, not exact fleet requirements.
- Future weather and real-time conditions are not incorporated.
- Historical demand patterns may not fully represent future demand.
- The statistical test may be affected by dependence between hourly observations.

## 9. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Joblib

## 10. How to Run

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Sigmoid_Parineeta_Soni
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis notebook:

```bash
jupyter notebook
```

Run the demand-query prototype:

```bash
python src/demand_query.py
```

## 11. Author

**Parineeta Soni**

Sigmoid Data Science Case Study
