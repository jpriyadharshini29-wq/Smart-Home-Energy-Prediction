# ======================
# IMPORT LIBRARIES
# ======================

import streamlit as st        # Used to build the web app UI
from utils.ui import load_css  # Custom CSS for styling


# ======================
# CONFIGURATION
# ======================

# Set page title and layout (wide screen layout)
st.set_page_config(page_title="Energy System", layout="wide")


# ======================
# LOAD CSS (STYLING)
# ======================

# Apply custom styles to improve UI appearance
load_css()


# ======================
# HERO SECTION (TOP HEADER)
# ======================

# Display main heading and description using HTML
st.markdown("""
<h1>⚡ Smart Home Energy Consumption</h1>
<p style='font-size:20px;color:gray;'>
Welcome to your Energy Management Dashboard
</p>
""", unsafe_allow_html=True)

# Show instructions for navigation
st.markdown("""
👉 Use the sidebar to navigate:

- 📝 Daily Input  
- 🔮 Predictions  
- 📊 Analytics  

Track, analyze, and optimize your electricity usage with AI.
""")

# Add a visual divider line
st.divider()


# =========================
# ABOUT SECTION
# =========================

# Section title
st.title("📘 About This Project")


# Display detailed project information
st.markdown("""
## ⚡ What is this project?
An **Energy Consumption Intelligence System** that analyzes household electricity usage using data and machine learning.

---

## 🎯 What does the system do?
- 🔌 Analyze energy usage (kWh)  
- 📈 Forecast future consumption  
- 🚨 Detect abnormal usage  
- 🌦 Study weather impact  
- ⚡ Find high-energy appliances  

---

## 🧠 How does it work?
Uses ML models:
- ARIMA, Prophet → forecasting  
- LSTM → sequence learning  
- SVM / Autoencoders → anomaly detection  

Based on:
- Time (hour, day, season)  
- Appliance usage  
- Temperature & humidity  
- User behavior  

---

## 📊 Key Insights
- 🔥 HVAC uses ~40%+ energy  
- ⏰ Peak: 7–9 AM, 6–9 PM  
- 🌡 Weather affects usage strongly  
- ⚡ Energy waste from poor habits  

---

## 🚀 Why is this useful?
- ✅ Understand usage  
- ✅ Detect issues early  
- ✅ Optimize appliance use  
- ✅ Reduce costs  

---

## 🏢 Who is this for?
- 🏠 Homeowners  
- 🏢 Businesses  
- ⚡ Energy managers  
- 🌆 Smart cities  

---

## 🔥 Key Features
- 📊 Data Explorer  
- 📈 Forecasting  
- 🚨 Anomaly Detection  
- 🌦 Weather Analysis  
- ⚙️ Optimization  
- 🤖 AI Assistant  
- 📉 Cost Analysis
""")