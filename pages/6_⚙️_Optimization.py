# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st        # For building the web app UI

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
st.title("⚙️ Optimization")


# =========================
# USER INPUT (SLIDER)
# =========================

# Create a slider input:
# Label → "Daily Usage"
# Min value → 0
# Max value → 50
# Default value → 20
usage = st.slider("Daily Usage", 0, 50, 20)


# =========================
# LOGIC (DECISION MAKING)
# =========================

# If usage is greater than 30 → show warning
if usage > 30:
    st.warning("⚠️ Reduce usage during peak hours")

# Otherwise → show success message
else:
    st.success("✅ Usage is optimal")