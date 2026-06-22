# Import Streamlit (for building the web app)
import streamlit as st

# Import pandas (for working with datasets)
import pandas as pd

# Import custom CSS loader (for styling)
from utils.ui import load_css
load_css()   # Apply custom styles


# =========================
# SIDEBAR (Navigation panel)
# =========================
st.sidebar.title("⚡ Navigation")   # Title shown on the left sidebar


# =========================
# DATA EXPLORER SECTION
# =========================

# Main page title
st.title("📂 Data Explorer")


# =========================
# LOAD DATA
# =========================

# Read the CSV file into a DataFrame
# A DataFrame is like a table (rows + columns)
df = pd.read_csv("data/smart_home_energy_consumption_large.csv")


# =========================
# SHOW FULL DATASET
# =========================

# Subheading for dataset display
st.subheader("Dataset")

# Display the entire dataset as a table
st.dataframe(df)


# =========================
# SHOW STATISTICS
# =========================

# Subheading for statistics
st.subheader("Statistics")

# .describe() gives summary statistics like:
# mean, min, max, standard deviation, etc.
st.write(df.describe())


# =========================
# SHOW COLUMN NAMES
# =========================

# Subheading for column names
st.subheader("Columns")

# Convert column names into a list and display them
st.write(list(df.columns))