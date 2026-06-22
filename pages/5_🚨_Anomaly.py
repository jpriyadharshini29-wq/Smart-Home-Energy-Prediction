# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st        # For building the web app UI
import pandas as pd          # For handling data (tables like Excel)

# Import custom CSS styling
from utils.ui import load_css
load_css()   # Apply styles to the app


# =========================
# SIDEBAR (Navigation)
# =========================

# Title shown on the left sidebar
st.sidebar.title("⚡ Navigation")


# =========================
# MAIN TITLE
# =========================

# Title of this page
st.title("🚨 Anomaly Detection")


# =========================
# LOAD DATA
# =========================

# Read CSV file into a DataFrame (table)
df = pd.read_csv("data/smart_home_energy_consumption_large.csv")


# =========================
# FIND ENERGY COLUMN
# =========================

# Find the first column that contains the word "energy"
# Example: "energy_usage", "total_energy", etc.
energy_col = [col for col in df.columns if 'energy' in col.lower()][0]


# =========================
# DEFINE ANOMALY THRESHOLD
# =========================

# Calculate threshold using:
# mean + (2 × standard deviation)
# Values above this are considered "anomalies"
threshold = df[energy_col].mean() + 2 * df[energy_col].std()


# =========================
# DETECT ANOMALIES
# =========================

# Filter rows where energy value is greater than threshold
anomalies = df[df[energy_col] > threshold]


# =========================
# SHOW RESULTS
# =========================

# Display number of anomalies found
st.write(f"Detected {len(anomalies)} anomalies")

# Show first few anomaly rows
st.dataframe(anomalies.head())


# =========================
# VISUALIZATION
# =========================

# Show full energy trend as a line chart
st.line_chart(df[energy_col])