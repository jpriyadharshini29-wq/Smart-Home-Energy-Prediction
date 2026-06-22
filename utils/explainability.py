import shap

def explain(model, X):
    explainer = shap.Explainer(model)
    shap_values = explainer(X)

    return shap_values