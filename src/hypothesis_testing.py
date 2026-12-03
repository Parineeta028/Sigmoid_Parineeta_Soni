
import pandas as pd
from scipy.stats import ttest_ind

def test_rush_hour_demand(df):
    working_days = df[df['workingday'] == 1].copy()

    rush_hours = working_days[
        working_days['hr'].isin([7, 8, 9, 17, 18, 19])
    ]['cnt']

    non_rush_hours = working_days[
        ~working_days['hr'].isin([7, 8, 9, 17, 18, 19])
    ]['cnt']

    statistic, p_value = ttest_ind(
        rush_hours,
        non_rush_hours,
        alternative='greater',
        equal_var=False
    )

    print("Mean rush-hour demand:", rush_hours.mean())
    print("Mean non-rush-hour demand:", non_rush_hours.mean())
    print("T-statistic:", statistic)
    print("P-value:", p_value)

    if p_value < 0.05:
        print("Reject H0: Rush-hour demand is significantly higher.")
    else:
        print("Fail to reject H0.")

    return statistic, p_value
