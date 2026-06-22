# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st              # For building the web app UI
import pandas as pd                # For handling data (tables)
import os                          # For file path operations
import numpy as np                 # For numerical operations
import matplotlib.pyplot as plt    # For plotting graphs

# Load custom CSS styling
from utils.ui import load_css
load_css()


# =========================
# SAFE SHAP IMPORT
# =========================
# SHAP is used for model explainability (optional library)
try:
    import shap
    shap_available = True   # If installed → use it
except:
    shap_available = False  # If not → skip it


# Import ML tools
from sklearn.model_selection import train_test_split   # For splitting data
from sklearn.linear_model import LinearRegression      # Simple model
from sklearn.ensemble import RandomForestRegressor     # Advanced model
from sklearn.metrics import mean_squared_error         # For evaluation

# Try importing XGBoost (optional)
try:
    from xgboost import XGBRegressor
    xgb_available = True
except:
    xgb_available = False


# =========================
# APP TITLE
# =========================
st.title("🤖 Advanced ML")


# =========================
# FILE PATH SETUP
# =========================

# Get base directory of project
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Build full path to dataset
file_path = os.path.join(BASE_DIR, "data", "history.csv")


# =========================
# LOAD DATA
# =========================

# Check if file exists
if not os.path.exists(file_path):
    st.error("❌ history.csv not found")
    st.stop()

# Read dataset
df = pd.read_csv(file_path)

# Check if dataset is empty
if df.empty:
    st.error("❌ Dataset is empty")
    st.stop()


# =========================
# VALIDATION
# =========================

# Ensure required column exists
if "energy" not in df.columns:
    st.error("❌ 'energy' column missing")
    st.stop()


# =========================
# SHOW DATA
# =========================

st.subheader("📄 Dataset Preview")

# Show first 5 rows of data
st.write(df.head())


# =========================
# PREPARE DATA (FEATURES & TARGET)
# =========================

# X = input features (everything except date, energy, cost)
X = df.drop(columns=["date", "energy", "cost"], errors="ignore")

# y = target variable (what we want to predict)
y = df["energy"]

# If no features exist → model can't work
if X.shape[1] == 0:
    st.error("❌ No features available")
    st.stop()


# =========================
# TRAIN TEST SPLIT
# =========================

# Split data into training and testing sets
# 80% training, 20% testing
# shuffle=False → keeps time order intact
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)


# =========================
# MODEL TRAINING
# =========================

models = {}

# Linear Regression model
lr = LinearRegression()
lr.fit(X_train, y_train)
models["Linear Regression"] = lr

# Random Forest model
rf = RandomForestRegressor(n_estimators=100)
rf.fit(X_train, y_train)
models["Random Forest"] = rf

# XGBoost model (if available)
if xgb_available:
    xgb = XGBRegressor()
    xgb.fit(X_train, y_train)
    models["XGBoost"] = xgb


# =========================
# MODEL PERFORMANCE
# =========================

st.subheader("📊 Model Performance")

results = []

# Evaluate each model
for name, model in models.items():
    preds = model.predict(X_test)   # Predictions
    rmse = np.sqrt(mean_squared_error(y_test, preds))  # Error metric
    results.append((name, rmse))

# Convert results into DataFrame
results_df = pd.DataFrame(results, columns=["Model", "RMSE"])

# Display results
st.dataframe(results_df)


# =========================
# BEST MODEL SELECTION
# =========================

# Choose model with lowest RMSE
best_model_name = min(results, key=lambda x: x[1])[0]
best_model = models[best_model_name]

st.success(f"🏆 Best Model: {best_model_name}")


# =========================
# MAKE PREDICTIONS
# =========================

preds = best_model.predict(X_test)

# Convert values to float arrays
y_test_vals = y_test.values.astype(float)
preds_vals = np.array(preds).astype(float)


# =========================
# DEBUG SECTION (VERY IMPORTANT)
# =========================

st.subheader("🔍 Debug Info")

# Show sample predictions vs actual values
st.write("Actual sample:", y_test_vals[:5])
st.write("Predicted sample:", preds_vals[:5])

# Show value ranges
st.write("Actual range:", float(np.min(y_test_vals)), "→", float(np.max(y_test_vals)))
st.write("Predicted range:", float(np.min(preds_vals)), "→", float(np.max(preds_vals)))

# Check prediction quality
variance = np.var(preds_vals)
unique_vals = len(np.unique(preds_vals))

st.write("Prediction variance:", variance)
st.write("Unique prediction values:", unique_vals)

# Detect useless model
if variance < 1e-6 or unique_vals < 5:
    st.error("🚨 Model is basically predicting a constant → your model is weak")


# =========================
# VISUALIZATION (GRAPH)
# =========================

st.subheader("📈 Actual vs Predicted")

# X-axis = sample index
x_axis = np.arange(len(y_test_vals))

# Create plot
fig, ax = plt.subplots(figsize=(10, 5))

# Scatter points (important for detecting flat predictions)
ax.scatter(x_axis, y_test_vals, label="Actual", s=40)
ax.scatter(x_axis, preds_vals, label="Predicted", s=40)

# Line plots
ax.plot(x_axis, y_test_vals, linewidth=1)
ax.plot(x_axis, preds_vals, linewidth=1)

# Labels and styling
ax.set_title("Actual vs Predicted")
ax.set_xlabel("Samples")
ax.set_ylabel("Energy")

ax.legend()
ax.grid(True)

# Show plot in Streamlit
st.pyplot(fig)


# =========================
# FEATURE IMPORTANCE
# =========================

st.subheader("🔥 Feature Importance")

# Only works for tree-based models
if hasattr(best_model, "feature_importances_"):
    importance = best_model.feature_importances_

    # Create DataFrame of features
    imp_df = pd.DataFrame({
        "Feature": X.columns,
        "Importance": importance
    }).sort_values(by="Importance", ascending=False)

    # Plot feature importance
    fig2, ax2 = plt.subplots()
    ax2.barh(imp_df["Feature"], imp_df["Importance"])
    ax2.invert_yaxis()

    st.pyplot(fig2)
else:
    st.info("Feature importance not available")


# =========================
# SHAP EXPLAINABILITY
# =========================

st.subheader("🧠 SHAP Explainability")

# Only run if SHAP is installed
if shap_available:
    try:
        # Create SHAP explainer
        explainer = shap.Explainer(best_model, X_train)

        # Calculate SHAP values
        shap_values = explainer(X_test)

        # Plot SHAP summary
        fig3 = plt.figure()
        shap.summary_plot(shap_values, X_test, show=False)

        st.pyplot(fig3)

    except Exception as e:
        st.warning(f"SHAP failed: {e}")
else:
    st.warning("SHAP not installed")