#!/usr/bin/env python3
"""
Test HTML rendering to verify if the issue is fixed
"""

import streamlit as st

def test_html_rendering():
    """Test basic HTML rendering"""
    
    # Test 1: Simple HTML
    st.markdown("""
    <div style="background: red; padding: 10px; color: white;">
        Simple HTML Test
    </div>
    """, unsafe_allow_html=True)
    
    # Test 2: HTML with f-string
    color = "#4A90E2"
    st.markdown(f"""
    <div style="background: {color}; padding: 10px; color: white;">
        F-string HTML Test: {color}
    </div>
    """, unsafe_allow_html=True)
    
    # Test 3: Complex HTML with RGBA
    def hex_to_rgba(hex_color, alpha):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {alpha})"
    
    bg_color = hex_to_rgba(color, 0.3)
    st.markdown(f"""
    <div style="background: {bg_color}; padding: 10px; border: 2px solid {color};">
        Complex HTML Test with RGBA: {bg_color}
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    st.title("HTML Rendering Test")
    test_html_rendering()