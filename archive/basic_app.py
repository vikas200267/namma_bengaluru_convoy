import streamlit as st
import datetime
from src.persona import get_persona_by_type

st.set_page_config(page_title="Basic Test", layout="wide")

st.title("🚁 BASIC HTML TEST")

# Test the persona system with very basic HTML
persona = get_persona_by_type('freshie')
greeting = persona.get_greeting()

st.subheader("Persona Test")

# Very basic HTML without complex styling
basic_html = f"""
<div style="background-color: lightblue; padding: 20px; border-radius: 10px;">
    <h3>{persona.persona_name} says:</h3>
    <p>"{greeting}"</p>
    <p>Time: {datetime.datetime.now().strftime('%H:%M:%S')}</p>
</div>
"""

st.markdown(basic_html, unsafe_allow_html=True)

# Test with even simpler HTML
st.subheader("Super Simple Test")
st.markdown('<div style="background: red; color: white; padding: 10px;">RED BOX</div>', unsafe_allow_html=True)
st.markdown('<div style="background: green; color: white; padding: 10px;">GREEN BOX</div>', unsafe_allow_html=True)
st.markdown('<div style="background: blue; color: white; padding: 10px;">BLUE BOX</div>', unsafe_allow_html=True)

st.write("---")
st.write("If you see colored boxes above, HTML is working.")
st.write("If you see HTML code like '<div style=...', there's a rendering issue.")