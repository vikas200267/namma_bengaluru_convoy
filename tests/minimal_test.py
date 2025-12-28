#!/usr/bin/env python3
"""
Minimal test to isolate HTML rendering issue
"""

import streamlit as st

st.set_page_config(page_title="Minimal Test", layout="wide")

st.title("Minimal HTML Test")

# Test the exact HTML that's being displayed as text
st.markdown("""
<div style="background: blue; color: white; padding: 20px; border-radius: 10px;">
    <h3>This should be a blue box</h3>
    <p>If you see HTML code instead of this blue box, there's a rendering issue.</p>
</div>
""", unsafe_allow_html=True)

# Test with comments like in the original
st.markdown("""
<div style="background: green; color: white; padding: 20px; margin: 10px 0;">
    <!-- This is a comment -->
    <div style="position: relative;">
        <h4>Test with HTML comments</h4>
        <p>This should be a green box with white text.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Test the specific problematic content
st.markdown("""
<div style="background: red; color: white; padding: 20px;">
    <!-- System Status Indicator -->
    <div style="position: absolute; top: 15px; left: 20px; display: flex; align-items: center; gap: 10px;">
        <div style="width: 12px; height: 12px; background: #00ff41; border-radius: 50%;"></div>
        <span style="font-family: monospace; font-size: 0.8rem; color: #00ff41;">SYSTEM ONLINE</span>
    </div>
    
    <!-- Main Title -->
    <h1>🚁 TEST TITLE</h1>
    
    <p>If you see this as a red box, HTML is working. If you see raw HTML code, there's an issue.</p>
</div>
""", unsafe_allow_html=True)