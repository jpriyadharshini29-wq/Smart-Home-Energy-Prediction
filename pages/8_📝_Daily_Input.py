import streamlit as st
import pandas as pd
import numpy as np
import joblib

from utils.ui import load_css

# ======================
# CONFIG
# ======================
st.set_page_config(page_title="Daily Input", layout="wide")
load_css()

# ======================
# HERO
# ======================
st.markdown("""
<h1 style='font-size:42px;'>⚡ Smart Energy Dashboard</h1>
<p style='font-size:18px;color:#555;'>AI-powered energy tracking and prediction</p>
""", unsafe_allow_html=True)

st.divider()

# ======================
# LAYOUT
# ======================
left, right = st.columns([2.2, 1])

# ======================
# INPUT PANEL
# ======================
with left:
    st.markdown("### 🏠 Appliance Usage")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        dishwasher = st.slider("🍽 Dishwasher", 0, 24, 1)
        microwave = st.slider("🔥 Microwave", 0, 24, 1)
        computer = st.slider("💻 Computer", 0, 24, 1)
        washing = st.slider("🧺 Washing Machine", 0, 24, 1)

    with col2:
        heater = st.slider("♨ Heater", 0, 24, 1)
        ac = st.slider("❄ Air Conditioning", 0, 24, 1)
        tv = st.slider("📺 TV", 0, 24, 1)
        lights = st.slider("💡 Lights", 0, 24, 1)

    st.markdown("</div>", unsafe_allow_html=True)

# ======================
# DATA PREP
# ======================
features = np.array([[dishwasher, heater, microwave, ac,
                      computer, tv, washing, lights]])

total_hours = np.sum(features)

# ======================
# ML MODEL
# ======================
try:
    model = joblib.load("models/model.pkl")
    prediction = model.predict(features)[0]
except:
    prediction = total_hours * 0.8  # fallback

estimated_cost = prediction * 5

# ======================
# RIGHT PANEL
# ======================
with right:
    st.markdown("### 📊 Insights")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.metric("⏱ Total Usage", f"{int(total_hours)} hrs")
    st.metric("⚡ Predicted Energy", f"{prediction:.2f} kWh")
    st.metric("💰 Estimated Cost", f"₹ {estimated_cost:.2f}")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)

    if total_hours < 10:
        st.success("✅ Efficient Usage")
    elif total_hours < 20:
        st.warning("⚠ Moderate Usage")
    else:
        st.error("🚨 High Consumption")

    st.markdown("</div>", unsafe_allow_html=True)

# ======================
# CHARTS
# ======================
st.markdown("## 📈 Energy Insights")

labels = ["Dishwasher","Heater","Microwave","AC","Computer","TV","Washing","Lights"]
values = [dishwasher, heater, microwave, ac, computer, tv, washing, lights]

df = pd.DataFrame({"Appliance": labels, "Usage": values})

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Usage Distribution")
    st.plotly_chart({
        "data": [{
            "labels": df["Appliance"],
            "values": df["Usage"],
            "type": "pie"
        }]
    })
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Appliance Usage")
    st.bar_chart(df.set_index("Appliance"))
    st.markdown("</div>", unsafe_allow_html=True)

# ======================
# TREND (SIMULATION)
# ======================
st.markdown("## 📊 Weekly Trend")

st.markdown('<div class="card">', unsafe_allow_html=True)

days = pd.date_range(end=pd.Timestamp.today(), periods=7)
usage = np.random.randint(5, 25, size=7)

trend_df = pd.DataFrame({"Date": days, "Usage": usage}).set_index("Date")

st.line_chart(trend_df)

st.markdown("</div>", unsafe_allow_html=True)# ======================
# IMPORT LIBRARIES
# ======================

import streamlit as st        # For building the web app UI
import pandas as pd          # For working with tables/data
import numpy as np           # For numerical operations
import joblib                # For loading saved ML models

from utils.ui import load_css   # Custom CSS for styling


# ======================
# CONFIGURATION
# ======================

# Set page title and layout (wide screen)
st.set_page_config(page_title="Daily Input", layout="wide")

# Apply custom styles
load_css()


# ======================
# HERO SECTION (HEADER)
# ======================

# Display main title and subtitle using HTML styling
st.markdown("""
<h1 style='font-size:42px;'>⚡ Smart Energy Dashboard</h1>
<p style='font-size:18px;color:#555;'>AI-powered energy tracking and prediction</p>
""", unsafe_allow_html=True)

# Add a divider line
st.divider()


# ======================
# LAYOUT (2 COLUMNS)
# ======================

# Create two columns: left (bigger), right (smaller)
left, right = st.columns([2.2, 1])


# ======================
# INPUT PANEL (LEFT SIDE)
# ======================

with left:
    st.markdown("### 🏠 Appliance Usage")

    # Start a styled card
    st.markdown('<div class="card">', unsafe_allow_html=True)

    # Create two columns inside left panel
    col1, col2 = st.columns(2)

    # First column of sliders
    with col1:
        dishwasher = st.slider("🍽 Dishwasher", 0, 24, 1)
        microwave = st.slider("🔥 Microwave", 0, 24, 1)
        computer = st.slider("💻 Computer", 0, 24, 1)
        washing = st.slider("🧺 Washing Machine", 0, 24, 1)

    # Second column of sliders
    with col2:
        heater = st.slider("♨ Heater", 0, 24, 1)
        ac = st.slider("❄ Air Conditioning", 0, 24, 1)
        tv = st.slider("📺 TV", 0, 24, 1)
        lights = st.slider("💡 Lights", 0, 24, 1)

    # End styled card
    st.markdown("</div>", unsafe_allow_html=True)


# ======================
# DATA PREPARATION
# ======================

# Combine all inputs into a single array (for ML model)
features = np.array([[dishwasher, heater, microwave, ac,
                      computer, tv, washing, lights]])

# Calculate total usage hours
total_hours = np.sum(features)


# ======================
# MACHINE LEARNING MODEL
# ======================

try:
    # Try loading trained model
    model = joblib.load("models/model.pkl")

    # Predict energy usage
    prediction = model.predict(features)[0]

except:
    # If model fails → use fallback logic
    prediction = total_hours * 0.8   # simple estimation

# Estimate cost (₹5 per unit)
estimated_cost = prediction * 5


# ======================
# RIGHT PANEL (RESULTS)
# ======================

with right:
    st.markdown("### 📊 Insights")

    # Card for metrics
    st.markdown('<div class="card">', unsafe_allow_html=True)

    # Show key metrics
    st.metric("⏱ Total Usage", f"{int(total_hours)} hrs")
    st.metric("⚡ Predicted Energy", f"{prediction:.2f} kWh")
    st.metric("💰 Estimated Cost", f"₹ {estimated_cost:.2f}")

    st.markdown("</div>", unsafe_allow_html=True)

    # Card for usage status
    st.markdown('<div class="card">', unsafe_allow_html=True)

    # Simple logic to classify usage
    if total_hours < 10:
        st.success("✅ Efficient Usage")
    elif total_hours < 20:
        st.warning("⚠ Moderate Usage")
    else:
        st.error("🚨 High Consumption")

    st.markdown("</div>", unsafe_allow_html=True)


# ======================
# CHARTS SECTION
# ======================

st.markdown("## 📈 Energy Insights")

# Labels for appliances
labels = ["Dishwasher","Heater","Microwave","AC","Computer","TV","Washing","Lights"]

# Corresponding usage values
values = [dishwasher, heater, microwave, ac, computer, tv, washing, lights]

# Create DataFrame for charts
df = pd.DataFrame({"Appliance": labels, "Usage": values})

# Create two columns for charts
col1, col2 = st.columns(2)

# PIE CHART
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Usage Distribution")

    # Plot pie chart using Plotly-style dict
    st.plotly_chart({
        "data": [{
            "labels": df["Appliance"],
            "values": df["Usage"],
            "type": "pie"
        }]
    })

    st.markdown("</div>", unsafe_allow_html=True)

# BAR CHART
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Appliance Usage")

    # Bar chart of usage
    st.bar_chart(df.set_index("Appliance"))

    st.markdown("</div>", unsafe_allow_html=True)


# ======================
# WEEKLY TREND (SIMULATION)
# ======================

st.markdown("## 📊 Weekly Trend")

st.markdown('<div class="card">', unsafe_allow_html=True)

# Generate last 7 days
days = pd.date_range(end=pd.Timestamp.today(), periods=7)

# Generate random usage values (simulation)
usage = np.random.randint(5, 25, size=7)

# Create DataFrame for trend
trend_df = pd.DataFrame({"Date": days, "Usage": usage}).set_index("Date")

# Show line chart
st.line_chart(trend_df)

st.markdown("</div>", unsafe_allow_html=True)