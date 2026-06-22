import numpy as np

def create_features(df):

    df['hour_sin'] = np.sin(2 * np.pi * df['hour'] / 24)
    df['hour_cos'] = np.cos(2 * np.pi * df['hour'] / 24)

    df['temp_rolling'] = df['temperature'].rolling(3).mean().bfill()

    return df