import streamlit as st
import datetime
from src.persona import get_persona_by_type

st.set_page_config(page_title="No HTML Version", layout="wide")

# Use Streamlit's built-in styling instead of HTML
st.title("🚁 NAMMA BENGALURU SURVIVAL GUIDE")
st.subheader("Mission Control Dashboard")
st.caption("Real-time intelligence for surviving Bengaluru's unique ecosystem")

# Create columns for layout
col1, col2, col3 = st.columns(3)

with col1:
    st.success("🟢 SYSTEM ONLINE")
    
with col2:
    st.info(f"🕐 {datetime.datetime.now().strftime('%H:%M:%S')} IST")
    
with col3:
    st.warning("⚡ LIVE DATA")

st.divider()

# Persona section using Streamlit components
persona = get_persona_by_type('freshie')
greeting = persona.get_greeting()

# Use Streamlit's container and styling
with st.container():
    st.subheader(f"🎭 {persona.persona_name} says:")
    
    # Use info box for the greeting
    st.info(f'"{greeting}"')
    
    # Status indicators
    col1, col2 = st.columns(2)
    with col1:
        st.success(f"🎯 {persona.persona_name} Mode Active")
    with col2:
        st.info(f"☀️ {datetime.datetime.now().strftime('%H:%M')}")

st.divider()

# Test different Streamlit components
st.subheader("Component Tests")

# Test success/error/warning boxes
st.success("✅ This is a success message")
st.error("❌ This is an error message") 
st.warning("⚠️ This is a warning message")
st.info("ℹ️ This is an info message")

# Test metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Temperature", "25.7°C", "1.2°C")
with col2:
    st.metric("Traffic", "Normal", "↓ 15%")
with col3:
    st.metric("Chaos Level", "3/10", "↓ 2")

st.write("---")
st.write("**This version uses NO HTML at all - only Streamlit's built-in components.**")
st.write("If this displays correctly, the issue is specifically with HTML rendering.")