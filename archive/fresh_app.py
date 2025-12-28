#!/usr/bin/env python3
"""
Fresh, clean version to test HTML rendering
"""

import streamlit as st
import datetime

# Basic page config
st.set_page_config(
    page_title="Fresh Test",
    page_icon="🚀",
    layout="wide"
)

# Simple title
st.title("🚀 Fresh HTML Test")

# Test 1: Very basic HTML
st.subheader("Test 1: Basic HTML")
st.markdown('<div style="background: red; color: white; padding: 10px;">RED BOX</div>', unsafe_allow_html=True)

# Test 2: The problematic content simplified
st.subheader("Test 2: System Status (Simplified)")
current_time = datetime.datetime.now().strftime('%H:%M:%S')

st.markdown(f'''
<div style="background: blue; color: white; padding: 20px; border-radius: 10px;">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <span style="color: #00ff41;">● SYSTEM ONLINE</span>
        </div>
        <div>
            🕐 {current_time}
        </div>
    </div>
    <h2>🚁 FRESH TEST TITLE</h2>
    <p>This should appear as a blue box with white text, not as HTML code.</p>
</div>
''', unsafe_allow_html=True)

# Test 3: Check if it's a specific character issue
st.subheader("Test 3: Character Test")
st.markdown("""
<div style="background: green; color: white; padding: 15px;">
    <h3>Character Test</h3>
    <p>Testing special characters: 🚁 ● 🕐 ✅ ❌</p>
    <p>Testing quotes: "double" 'single'</p>
</div>
""", unsafe_allow_html=True)

# Instructions
st.markdown("---")
st.markdown("""
**Instructions:**
- If you see colored boxes above, HTML is working correctly
- If you see raw HTML code (like `<div style="..."`), there's a rendering issue
- Try refreshing the page with Ctrl+F5 (hard refresh)
- Try opening in an incognito/private browser window
""")

# Show current Streamlit version
st.markdown(f"**Streamlit Version:** {st.__version__}")