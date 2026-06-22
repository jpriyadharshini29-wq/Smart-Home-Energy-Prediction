import pandas as pd

def forecast(model, features, input_data, steps=5):

    preds = []

    for i in range(steps):
        input_data['hour'] = (input_data['hour'] + 1) % 24

        df = pd.DataFrame([input_data])
        df = pd.get_dummies(df)
        df = df.reindex(columns=features, fill_value=0)

        pred = model.predict(df)[0]
        preds.append(pred)

    return preds