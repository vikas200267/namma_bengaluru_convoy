import streamlit as st

st.title("Simple HTML Test")

# Test 1: Absolute basic HTML
st.write("Test 1: Basic HTML")
st.markdown('<p style="color: red;">This should be red text</p>', unsafe_allow_html=True)

# Test 2: Show what we're actually generating
st.write("Test 2: What we're generating")
html_content = '<div style="background: blue; color: white; padding: 10px;">Blue box</div>'
st.write("HTML content:", html_content)
st.markdown(html_content, unsafe_allow_html=True)

# Test 3: Check if it's the specific content causing issues
st.write("Test 3: Problematic content")
problematic_html = '''
<div style="background: green; padding: 20px;">
    <!-- System Status Indicator -->
    <div style="color: white;">
        <span>SYSTEM ONLINE</span>
    </div>
    <h2>TEST TITLE</h2>
</div>
'''
st.markdown(problematic_html, unsafe_allow_html=True)

st.write("If you see HTML code above instead of colored boxes, screenshot and show me exactly what you see.")