#!/usr/bin/env python3
"""
Debug version to isolate HTML rendering issue
"""

import streamlit as st
import datetime

st.set_page_config(page_title="Debug HTML", layout="wide")

st.title("HTML Rendering Debug")

# Test 1: Simple HTML
st.subheader("Test 1: Simple HTML")
st.markdown("""
<div style="background: red; color: white; padding: 10px;">
    This should be a red box with white text
</div>
""", unsafe_allow_html=True)

# Test 2: F-string HTML
st.subheader("Test 2: F-string HTML")
color = "#4A90E2"
name = "Test User"
st.markdown(f"""
<div style="background: {color}; color: white; padding: 10px;">
    Hello {name}! This should be a blue box.
</div>
""", unsafe_allow_html=True)

# Test 3: Complex HTML like in the app
st.subheader("Test 3: Complex HTML")
try:
    current_time = datetime.datetime.now().strftime('%H:%M:%S')
    st.markdown(f"""
    <div style="
        background: linear-gradient(145deg, rgba(74, 144, 226, 0.25), rgba(74, 144, 226, 0.10));
        backdrop-filter: blur(20px);
        padding: 25px;
        border-radius: 20px;
        margin: 20px 0;
        border: 2px solid rgba(74, 144, 226, 0.40);
        position: relative;
        overflow: hidden;
    ">
        <!-- Time indicator -->
        <div style="
            position: absolute;
            top: 15px;
            right: 20px;
            font-size: 1.2rem;
            color: white;
        ">🕐 {current_time}</div>
        
        <!-- Main content -->
        <div style="position: relative; z-index: 2; margin-top: 10px;">
            <h4 style="
                color: {color};
                margin: 0 0 15px 0;
                font-size: 1.4rem;
                font-weight: 700;
            ">Debug Test Says:</h4>
            
            <div style="
                background: rgba(255,255,255,0.05);
                padding: 15px;
                border-radius: 12px;
                border-left: 4px solid {color};
                backdrop-filter: blur(10px);
            ">
                <p style="
                    margin: 0;
                    font-style: italic;
                    font-size: 1.1rem;
                    line-height: 1.6;
                    color: rgba(255,255,255,0.95);
                ">"This is a complex HTML test with multiple nested elements."</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.success("✅ Complex HTML rendered successfully!")
    
except Exception as e:
    st.error(f"❌ Error in complex HTML: {e}")

# Test 4: Check if the issue is with specific content
st.subheader("Test 4: Problematic Content")
st.write("If you see HTML code as text below, that's the problem:")

# This might be what's causing the issue
test_html = f"""
<div style="background: {color}; padding: 10px;">
    <!-- System Status Indicator -->
    <div style="position: absolute; top: 15px; left: 20px;">
        <span>SYSTEM ONLINE</span>
    </div>
    <p>Test content with comments</p>
</div>
"""

st.markdown(test_html, unsafe_allow_html=True)