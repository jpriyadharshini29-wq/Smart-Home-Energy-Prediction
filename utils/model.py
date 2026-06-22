from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import joblib


def train(df):
    df = pd.get_dummies(df, columns=['appliance'])

    features = ['temperature', 'hour', 'month', 'household_size'] + \
               [c for c in df.columns if c.startswith('appliance_')]

    X = df[features]
    y = df['energy']

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    joblib.dump((model, features), "models/trained_model.pkl")

    return model, features


def load_model():
    model, features = joblib.load("models/trained_model.pkl")
    return model, features


def predict(model, features, input_data):
    df = pd.DataFrame([input_data])
    df = pd.get_dummies(df)
    df = df.reindex(columns=features, fill_value=0)

    return model.predict(df)[0]