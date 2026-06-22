# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st        # Used to build the web app interface

# Import custom CSS styling (for better UI look)
from utils.ui import load_css
load_css()   # Apply the custom styles


# =========================
# SIDEBAR (Navigation)
# =========================

# This adds a title in the left sidebar
st.sidebar.title("⚡ Navigation")


# =========================
# MAIN TITLE
# =========================

# This is the main heading shown on the page
st.title("🤖 AI Assistant")


# =========================
# USER INPUT
# =========================

# Creates a text input box where user can type a question
user_input = st.text_input("Ask something:")


# =========================
# RESPONSE LOGIC
# =========================

# If the user has typed something (input is not empty)
if user_input:
    
    # Show a fixed suggestion message
    st.write("💡 Try reducing usage during peak hours.")