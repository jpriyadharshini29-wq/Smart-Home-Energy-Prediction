import pandas as pd

def validate(df):
    if df.isnull().sum().sum() > 0:
        df = df.dropna()

    if 'energy' not in df.columns:
        raise ValueError("Missing energy column")

    return df