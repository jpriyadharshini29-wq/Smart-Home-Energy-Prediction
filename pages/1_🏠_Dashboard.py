# Import required libraries
import pandas as pd          # For handling data (like Excel tables)
import os                    # For checking if files exist
import streamlit as st       # For building the web app UI

# Import custom CSS loader (for styling the app)
from utils.ui import load_css
load_css()   # Apply custom styles


# =========================
# SIDEBAR (Navigation panel)
# =========================
st.sidebar.title("⚡ Navigation")  # Title shown in left sidebar


# =========================
# MAIN TITLE
# =========================
st.title("📊 Energy Dashboard")   # Main heading of the app


# =========================
# LOAD DATA
# =========================
file_path = "data/history.csv"   # Path to your CSV file

# Check if the file exists
if os.path.exists(file_path):
    df = pd.read_csv(file_path)   # Load CSV data into a DataFrame
else:
    st.warning("No data yet. Please add daily input.")  # Show warning
    st.stop()   # Stop the app execution if no data


# =========================
# KPI SECTION (Top metrics)
# =========================
# Create 3 columns for displaying key stats
col1, col2, col3 = st.columns(3)

# Total energy consumed (sum of 'energy' column)
col1.metric("Total Energy", f"{df['energy'].sum():.2f} kWh")

# Total cost (sum of 'cost' column)
col2.metric("Total Cost", f"₹ {df['cost'].sum():.2f}")

# Average daily cost
col3.metric("Avg Daily Cost", f"₹ {df['cost'].mean():.2f}")


# Add a visual divider line
st.divider()


# =========================
# CHARTS SECTION
# =========================

# Energy usage trend over time
st.subheader("📈 Energy Trend")
st.line_chart(df["energy"])   # Line chart for energy

# Cost trend over time
st.subheader("💰 Cost Trend")
st.line_chart(df["cost"])     # Line chart for cost


# =========================
# INSIGHTS SECTION
# =========================
st.subheader("💡 Insights")

# Get the most recent cost value (last row)
latest_cost = df["cost"].iloc[-1]

# Compare latest cost with average cost
if latest_cost > df["cost"].mean():
    # If today's cost is higher than average → show warning
    st.warning("⚠️ Today's cost is higher than average. Reduce AC usage.")
else:
    # If under control → show success message
    st.success("✅ Your usage is under control.")


# =========================
# HISTORY TABLE
# =========================
st.subheader("📅 Daily History")

# Show last 10 records from the dataset
st.dataframe(df.tail(10))