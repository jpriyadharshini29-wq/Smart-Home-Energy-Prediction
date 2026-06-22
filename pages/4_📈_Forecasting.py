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
st.title("📈 Forecasting")


# =========================
# LOAD DATA
# =========================

# Read CSV file into a DataFrame (table)
df = pd.read_csv("data/smart_home_energy_consumption_large.csv")


# =========================
# FIND ENERGY COLUMN
# =========================

# This finds the first column that contains the word "energy"
# Example: "energy_usage", "total_energy", etc.
energy_col = [col for col in df.columns if 'energy' in col.lower()][0]


# =========================
# SHOW TREND (LAST 100 VALUES)
# =========================

# Display a line chart of the last 100 data points
st.line_chart(df[energy_col].tail(100))


# =========================
# INFO MESSAGE
# =========================

# Inform user this is a basic version
st.info("Basic trend shown. Upgrade with Prophet/LSTM later.")