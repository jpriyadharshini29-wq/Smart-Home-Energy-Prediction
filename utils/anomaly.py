from sklearn.ensemble import IsolationForest

def detect(df):

    if 'energy' not in df.columns:
        return df

    model = IsolationForest(contamination=0.05, random_state=42)
    df['anomaly'] = model.fit_predict(df[['energy']])

    return df[df['anomaly'] == -1]