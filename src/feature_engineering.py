
import numpy as np
import pandas as pd

def prepare_features(df):
    data = df.copy()

    data['dteday'] = pd.to_datetime(data['dteday'])

    data['hour_sin'] = np.sin(2 * np.pi * data['hr'] / 24)
    data['hour_cos'] = np.cos(2 * np.pi * data['hr'] / 24)

    data['month_sin'] = np.sin(2 * np.pi * data['mnth'] / 12)
    data['month_cos'] = np.cos(2 * np.pi * data['mnth'] / 12)

    data = data.drop(columns=[
        'instant', 'dteday', 'casual', 'registered'
    ])

    return data
