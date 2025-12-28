"""
Namma Bengaluru Survival Guide - Ultra Premium Colorful UI
Stunning effects, real Bengaluru images, colorful design, smooth transitions
"""

import streamlit as st
from datetime import datetime
from src.traffic_engine import TrafficEngine, TripCalculator
from src.slang_translator import SlangTranslator
from src.live_data import LiveDataEngine
from src.persona import get_persona_by_type
from src.vibe_radar import VibeRadarEngine

st.set_page_config(layout='wide', page_title='Namma Bengaluru Survival Guide', initial_sidebar_state="collapsed")

# Ultra Colorful CSS - Part 1
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/remixicon@3.5.0/fonts/remixicon.css" rel="stylesheet">

<style>
    #MainMenu, footer, header, .stDeployButton {visibility: hidden; display: none;}
    
    .stApp {
        background: linear-gradient(125deg, #1a0a2e 0%, #16213e 15%, #0f3460 30%, #1a1a4e 45%, #2d1b4e 60%, #1e3a5f 75%, #0a1628 100%);
        background-size: 400% 400%;
        animation: megaGradient 20s ease infinite;
    }
    
    @keyframes megaGradient {
        0%, 100% { background-position: 0% 50%; }
        25% { background-position: 50% 0%; }
        50% { background-position: 100% 50%; }
        75% { background-position: 50% 100%; }
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        inset: 0;
        background: 
            radial-gradient(circle at 10% 20%, rgba(255, 0, 128, 0.15) 0%, transparent 40%),
            radial-gradient(circle at 90% 80%, rgba(0, 255, 200, 0.12) 0%, transparent 40%),
            radial-gradient(circle at 50% 10%, rgba(255, 200, 0, 0.1) 0%, transparent 35%),
            radial-gradient(circle at 20% 90%, rgba(100, 0, 255, 0.12) 0%, transparent 40%),
            radial-gradient(circle at 80% 30%, rgba(0, 200, 255, 0.1) 0%, transparent 35%),
            radial-gradient(circle at 60% 60%, rgba(255, 100, 100, 0.08) 0%, transparent 45%);
        pointer-events: none;
        animation: floatOrbs 15s ease-in-out infinite;
    }
    
    @keyframes floatOrbs {
        0%, 100% { transform: scale(1) rotate(0deg); }
        50% { transform: scale(1.05) rotate(3deg); }
    }
    
    ::-webkit-scrollbar { width: 10px; }
    ::-webkit-scrollbar-track { background: rgba(0,0,0,0.2); }
    ::-webkit-scrollbar-thumb { 
        background: linear-gradient(180deg, #ff0080, #00ffcc, #7c3aed, #ff6b35); 
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# CSS Part 2 - Hero & Status
st.markdown("""
<style>
    .hero-section {
        text-align: center;
        padding: 30px 20px 20px;
    }
    
    .live-badge {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        padding: 10px 22px;
        background: linear-gradient(135deg, rgba(0,255,200,0.2), rgba(255,0,128,0.15));
        border: 1px solid rgba(0,255,200,0.5);
        border-radius: 30px;
        font-size: 0.75rem;
        font-weight: 700;
        color: #00ffcc;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 15px;
        animation: badgeGlow 2s ease-in-out infinite;
    }
    
    @keyframes badgeGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(0,255,200,0.4); }
        50% { box-shadow: 0 0 40px rgba(0,255,200,0.7), 0 0 60px rgba(255,0,128,0.3); }
    }
    
    .live-dot {
        width: 10px; height: 10px;
        background: linear-gradient(135deg, #00ffcc, #00ff88);
        border-radius: 50%;
        animation: pulse 1.5s ease-in-out infinite;
        box-shadow: 0 0 15px #00ffcc;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.5); opacity: 0.5; }
    }
    
    .hero-title {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(3rem, 9vw, 5.5rem);
        font-weight: 800;
        background: linear-gradient(135deg, #fff 0%, #ff0080 20%, #00ffcc 40%, #ffcc00 60%, #7c3aed 80%, #fff 100%);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        line-height: 1;
        letter-spacing: -3px;
        animation: rainbowShift 4s ease infinite;
        filter: drop-shadow(0 0 30px rgba(255,0,128,0.3));
    }
    
    @keyframes rainbowShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .scroll-container {
        overflow: hidden;
        white-space: nowrap;
        margin: 15px 0;
        mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent);
        -webkit-mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent);
    }
    
    .scroll-text {
        display: inline-block;
        animation: scroll 25s linear infinite;
        font-size: 1.1rem;
        color: rgba(255,255,255,0.6);
        font-weight: 400;
    }
    
    @keyframes scroll {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); }
    }
    
    .status-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 12px;
        max-width: 1000px;
        margin: 20px auto;
        padding: 18px;
        background: linear-gradient(135deg, rgba(0,0,0,0.4), rgba(30,30,60,0.3));
        border-radius: 20px;
        border: 1px solid rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
    }
    
    .stat-box {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 14px;
        background: linear-gradient(135deg, rgba(255,255,255,0.08), rgba(255,255,255,0.02));
        border-radius: 16px;
        border: 1px solid rgba(255,255,255,0.1);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .stat-box:hover {
        transform: translateY(-5px) scale(1.02);
        border-color: rgba(0,255,200,0.4);
        box-shadow: 0 15px 40px rgba(0,255,200,0.15);
    }
    
    .stat-icon {
        width: 48px; height: 48px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.4rem;
        position: relative;
        overflow: hidden;
    }
    
    .stat-icon::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(180deg, rgba(255,255,255,0.3) 0%, transparent 60%);
    }
    
    .stat-icon.temp { background: linear-gradient(135deg, #ff6b6b, #ff0044); box-shadow: 0 8px 25px rgba(255,0,68,0.4); }
    .stat-icon.humid { background: linear-gradient(135deg, #00d4ff, #0099cc); box-shadow: 0 8px 25px rgba(0,212,255,0.4); }
    .stat-icon.wind { background: linear-gradient(135deg, #a855f7, #7c3aed); box-shadow: 0 8px 25px rgba(124,58,237,0.4); }
    .stat-icon.weather { background: linear-gradient(135deg, #00ffcc, #00cc99); box-shadow: 0 8px 25px rgba(0,255,204,0.4); }
    .stat-icon.traffic { background: linear-gradient(135deg, #ff0080, #cc0066); box-shadow: 0 8px 25px rgba(255,0,128,0.4); }
    
    .stat-val { font-family: 'Space Grotesk'; font-size: 1.15rem; font-weight: 700; color: #fff; }
    .stat-lbl { font-size: 0.65rem; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 1px; }
</style>
""", unsafe_allow_html=True)

# CSS Part 3 - Section Headers & Cards
st.markdown("""
<style>
    .section-hdr {
        display: flex;
        align-items: center;
        gap: 18px;
        margin-bottom: 28px;
        padding-bottom: 16px;
        border-bottom: 2px solid;
        border-image: linear-gradient(90deg, #ff0080, #00ffcc, #7c3aed, transparent) 1;
    }
    
    .sec-icon {
        width: 56px; height: 56px;
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        position: relative;
        animation: iconFloat 3s ease-in-out infinite;
    }
    
    @keyframes iconFloat {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    
    .sec-icon::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(180deg, rgba(255,255,255,0.3) 0%, transparent 50%);
        border-radius: 16px;
    }
    
    .sec-icon.teal { background: linear-gradient(135deg, #00ffcc, #00cc99); box-shadow: 0 10px 30px rgba(0,255,204,0.4); }
    .sec-icon.pink { background: linear-gradient(135deg, #ff0080, #ff4da6); box-shadow: 0 10px 30px rgba(255,0,128,0.4); }
    .sec-icon.purple { background: linear-gradient(135deg, #a855f7, #7c3aed); box-shadow: 0 10px 30px rgba(168,85,247,0.4); }
    .sec-icon.orange { background: linear-gradient(135deg, #ff6b35, #ff4500); box-shadow: 0 10px 30px rgba(255,107,53,0.4); }
    .sec-icon.blue { background: linear-gradient(135deg, #00d4ff, #0099ff); box-shadow: 0 10px 30px rgba(0,212,255,0.4); }
    .sec-icon.yellow { background: linear-gradient(135deg, #ffcc00, #ff9500); box-shadow: 0 10px 30px rgba(255,204,0,0.4); }
    .sec-icon.red { background: linear-gradient(135deg, #ff4444, #cc0000); box-shadow: 0 10px 30px rgba(255,68,68,0.4); }
    .sec-icon.green { background: linear-gradient(135deg, #00ff88, #00cc66); box-shadow: 0 10px 30px rgba(0,255,136,0.4); }
    
    .sec-title { font-family: 'Outfit'; font-size: 1.8rem; font-weight: 700; color: #fff; margin: 0; }
    .sec-sub { font-size: 0.9rem; color: rgba(255,255,255,0.5); margin: 4px 0 0 0; }
    
    .glass-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1), rgba(255,255,255,0.02));
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 24px;
        padding: 28px;
        position: relative;
        overflow: hidden;
        transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.7s;
    }
    
    .glass-card:hover::before { left: 100%; }
    
    .glass-card:hover {
        transform: translateY(-8px);
        border-color: rgba(0,255,200,0.4);
        box-shadow: 0 25px 60px rgba(0,255,200,0.15);
    }
    
    .persona-avatar {
        width: 85px; height: 85px;
        margin: 0 auto 14px;
        border-radius: 20px;
        overflow: hidden;
        border: 3px solid rgba(255,255,255,0.2);
        box-shadow: 0 15px 40px rgba(0,0,0,0.4);
        transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
    }
    
    .persona-avatar:hover {
        transform: scale(1.1) rotate(3deg);
        border-color: #00ffcc;
        box-shadow: 0 20px 50px rgba(0,255,200,0.3);
    }
    
    .persona-avatar img { width: 100%; height: 100%; object-fit: cover; }
    
    .persona-icon {
        width: 100%; height: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
    }
    
    .persona-icon.freshie { background: linear-gradient(135deg, #00d4ff, #0099cc); }
    .persona-icon.techie { background: linear-gradient(135deg, #a855f7, #7c3aed); }
    .persona-icon.local { background: linear-gradient(135deg, #ff6b35, #ff4500); }
    
    .active-tag {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        padding: 5px 12px;
        background: linear-gradient(135deg, rgba(0,255,200,0.2), rgba(0,255,136,0.15));
        border: 1px solid rgba(0,255,200,0.5);
        border-radius: 15px;
        font-size: 0.65rem;
        color: #00ffcc;
        font-weight: 700;
        text-transform: uppercase;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# CSS Part 4 - Translator & Response
st.markdown("""
<style>
    .stTextArea textarea {
        background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02)) !important;
        border: 2px solid rgba(255,255,255,0.15) !important;
        border-radius: 18px !important;
        color: #fff !important;
        font-size: 1.05rem !important;
        padding: 20px !important;
        transition: all 0.4s ease !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #00ffcc !important;
        box-shadow: 0 0 0 4px rgba(0,255,200,0.2), 0 15px 40px rgba(0,255,200,0.15) !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, rgba(255,255,255,0.1), rgba(255,255,255,0.05)) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 14px !important;
        color: #fff !important;
        font-weight: 600 !important;
        padding: 12px 24px !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02) !important;
        border-color: rgba(0,255,200,0.4) !important;
        box-shadow: 0 12px 30px rgba(0,255,200,0.2) !important;
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #00ffcc, #00cc99) !important;
        border: none !important;
        color: #0a0a0f !important;
        font-weight: 700 !important;
        box-shadow: 0 8px 30px rgba(0,255,200,0.5) !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #00ffdd, #00ddaa) !important;
        box-shadow: 0 15px 50px rgba(0,255,200,0.6) !important;
    }
    
    .response-card {
        background: linear-gradient(135deg, rgba(0,255,200,0.12), rgba(0,200,255,0.08));
        border-left: 5px solid #00ffcc;
        border-radius: 0 22px 22px 0;
        padding: 30px;
        margin: 25px 0;
        position: relative;
        overflow: hidden;
        animation: slideIn 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .response-card::before {
        content: '';
        position: absolute;
        top: -50%; right: -30%;
        width: 80%; height: 200%;
        background: radial-gradient(circle, rgba(0,255,200,0.15) 0%, transparent 60%);
        animation: rotateGlow 8s linear infinite;
    }
    
    @keyframes rotateGlow {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .response-card.techie {
        background: linear-gradient(135deg, rgba(168,85,247,0.12), rgba(124,58,237,0.08));
        border-left-color: #a855f7;
    }
    .response-card.techie::before { background: radial-gradient(circle, rgba(168,85,247,0.15) 0%, transparent 60%); }
    
    .response-card.freshie {
        background: linear-gradient(135deg, rgba(0,212,255,0.12), rgba(0,153,255,0.08));
        border-left-color: #00d4ff;
    }
    .response-card.freshie::before { background: radial-gradient(circle, rgba(0,212,255,0.15) 0%, transparent 60%); }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-40px) scale(0.95); }
        to { opacity: 1; transform: translateX(0) scale(1); }
    }
    
    .resp-text { font-size: 1.35rem; font-weight: 600; color: #fff; line-height: 1.6; margin-bottom: 12px; position: relative; z-index: 1; }
    .resp-meta { display: flex; align-items: center; gap: 10px; color: rgba(255,255,255,0.5); font-size: 0.85rem; position: relative; z-index: 1; }
</style>
""", unsafe_allow_html=True)

# CSS Part 5 - Gallery & Features
st.markdown("""
<style>
    .gallery-row {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 18px;
        margin: 20px 0;
    }
    
    .gallery-card {
        position: relative;
        border-radius: 20px;
        overflow: hidden;
        aspect-ratio: 4/3;
        box-shadow: 0 15px 40px rgba(0,0,0,0.5);
        transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        cursor: pointer;
    }
    
    .gallery-card::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(180deg, transparent 30%, rgba(0,0,0,0.9) 100%);
        z-index: 1;
        transition: all 0.4s;
    }
    
    .gallery-card:hover {
        transform: translateY(-12px) scale(1.03);
        box-shadow: 0 30px 60px rgba(0,255,200,0.2), 0 0 0 3px rgba(0,255,200,0.4);
    }
    
    .gallery-card:hover::before {
        background: linear-gradient(180deg, rgba(0,255,200,0.1) 0%, rgba(0,0,0,0.95) 100%);
    }
    
    .gallery-card img {
        width: 100%; height: 100%;
        object-fit: cover;
        transition: transform 0.6s ease;
    }
    
    .gallery-card:hover img { transform: scale(1.15); }
    
    .gallery-info {
        position: absolute;
        bottom: 0; left: 0; right: 0;
        padding: 18px;
        z-index: 2;
        transform: translateY(5px);
        transition: all 0.4s;
    }
    
    .gallery-card:hover .gallery-info { transform: translateY(0); }
    
    .gallery-title { font-family: 'Outfit'; font-size: 1rem; font-weight: 700; color: #fff; margin: 0 0 4px 0; }
    .gallery-desc { font-size: 0.75rem; color: rgba(255,255,255,0.7); margin: 0; }
    
    .stExpander {
        background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02)) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 18px !important;
        overflow: hidden;
        transition: all 0.4s ease !important;
    }
    
    .stExpander:hover {
        border-color: rgba(0,255,200,0.3) !important;
        box-shadow: 0 10px 30px rgba(0,255,200,0.1) !important;
    }
    
    .stMetric {
        background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));
        padding: 18px;
        border-radius: 16px;
        border: 1px solid rgba(255,255,255,0.1);
        transition: all 0.4s ease;
    }
    
    .stMetric:hover {
        border-color: rgba(0,255,200,0.3);
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(0,255,200,0.1);
    }
    
    .stMetric label { color: rgba(255,255,255,0.6) !important; }
    .stMetric [data-testid="stMetricValue"] { color: #fff !important; font-family: 'Space Grotesk' !important; font-size: 1.5rem !important; }
    
    hr {
        border: none !important;
        height: 2px !important;
        background: linear-gradient(90deg, transparent, #ff0080, #00ffcc, #7c3aed, transparent) !important;
        margin: 45px 0 !important;
    }
    
    .footer-area {
        text-align: center;
        padding: 50px 20px 30px;
        margin-top: 50px;
        border-top: 2px solid;
        border-image: linear-gradient(90deg, transparent, #ff0080, #00ffcc, transparent) 1;
    }
    
    .footer-logo {
        font-family: 'Outfit';
        font-size: 1.4rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00ffcc, #ff0080);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    
    .footer-txt { color: rgba(255,255,255,0.4); font-size: 0.85rem; line-height: 1.7; }
    
    .feature-icon {
        width: 50px; height: 50px;
        border-radius: 14px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.4rem;
        margin-right: 12px;
        vertical-align: middle;
    }
    
    .feature-icon.fare { background: linear-gradient(135deg, #00ff88, #00cc66); box-shadow: 0 8px 20px rgba(0,255,136,0.3); }
    .feature-icon.food { background: linear-gradient(135deg, #ff6b35, #ff4500); box-shadow: 0 8px 20px rgba(255,107,53,0.3); }
    .feature-icon.vibe { background: linear-gradient(135deg, #a855f7, #7c3aed); box-shadow: 0 8px 20px rgba(168,85,247,0.3); }
    .feature-icon.wisdom { background: linear-gradient(135deg, #ffcc00, #ff9500); box-shadow: 0 8px 20px rgba(255,204,0,0.3); }
</style>
""", unsafe_allow_html=True)

# Session state
if 'persona_type' not in st.session_state:
    st.session_state.persona_type = 'local'
if 'translator_input' not in st.session_state:
    st.session_state.translator_input = ''
if 'show_translation' not in st.session_state:
    st.session_state.show_translation = False
if 'translation_result' not in st.session_state:
    st.session_state.translation_result = ''

@st.cache_data(ttl=300)
def get_weather():
    return LiveDataEngine().get_bengaluru_weather()

@st.cache_data(ttl=600)
def get_traffic():
    return LiveDataEngine().get_traffic_weather_correlation()

def render_hero():
    weather = get_weather()
    traffic = get_traffic()
    
    scroll_txt = "Your intelligent survival companion for navigating the Silicon Valley of India with live weather, traffic insights, and authentic cultural translation"
    
    st.markdown(f"""
    <div class="hero-section">
        <div class="live-badge">
            <div class="live-dot"></div>
            <span>Live Real-Time Data</span>
        </div>
        <h1 class="hero-title">Namma Bengaluru</h1>
        <div class="scroll-container">
            <span class="scroll-text">{scroll_txt} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {scroll_txt} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    rain_icon = "ri-heavy-showers-line" if weather['is_raining'] else "ri-sun-line"
    rain_txt = "Raining" if weather['is_raining'] else "Clear"
    traffic_txt = "Smooth" if traffic['traffic_multiplier'] < 1.5 else "Moderate" if traffic['traffic_multiplier'] < 2 else "Heavy"
    
    st.markdown(f"""
    <div class="status-grid">
        <div class="stat-box">
            <div class="stat-icon temp"><i class="ri-temp-hot-line" style="color:#fff;"></i></div>
            <div><div class="stat-val">{weather['temperature']}°C</div><div class="stat-lbl">Temperature</div></div>
        </div>
        <div class="stat-box">
            <div class="stat-icon humid"><i class="ri-drop-line" style="color:#fff;"></i></div>
            <div><div class="stat-val">{weather['humidity']:.0f}%</div><div class="stat-lbl">Humidity</div></div>
        </div>
        <div class="stat-box">
            <div class="stat-icon wind"><i class="ri-windy-line" style="color:#fff;"></i></div>
            <div><div class="stat-val">{weather['wind_speed']} km/h</div><div class="stat-lbl">Wind</div></div>
        </div>
        <div class="stat-box">
            <div class="stat-icon weather"><i class="{rain_icon}" style="color:#fff;"></i></div>
            <div><div class="stat-val">{rain_txt}</div><div class="stat-lbl">Weather</div></div>
        </div>
        <div class="stat-box">
            <div class="stat-icon traffic"><i class="ri-roadster-line" style="color:#fff;"></i></div>
            <div><div class="stat-val">{traffic_txt}</div><div class="stat-lbl">Traffic {traffic['traffic_multiplier']}x</div></div>
        </div>
    </div>
    <div style="text-align:center;margin-bottom:25px;">
        <span style="font-size:0.7rem;color:rgba(255,255,255,0.35);">
            <i class="ri-radar-line" style="margin-right:5px;color:#00ffcc;"></i>
            Source: {weather.get('data_source', 'live_api').replace('_', ' ').upper()} | Updated: {datetime.now().strftime('%H:%M:%S')}
        </span>
    </div>
    """, unsafe_allow_html=True)

def render_personas():
    st.markdown("---")
    st.markdown("""
    <div class="section-hdr">
        <div class="sec-icon purple"><i class="ri-group-line" style="color:#fff;"></i></div>
        <div><h2 class="sec-title">Choose Your Guide</h2><p class="sec-sub">Select a persona that matches your Bengaluru experience</p></div>
    </div>
    """, unsafe_allow_html=True)
    
    personas = [
        ('freshie', 'The Freshie', 'New to the city, safety-focused guidance', 'ri-user-star-line'),
        ('techie', 'The Techie', 'Data-driven insights with tech jargon', 'ri-code-box-line'),
        ('local', 'The O.G. Local', 'Street-smart tips with authentic slang', 'ri-home-smile-line')
    ]
    
    cols = st.columns(3)
    for i, (key, name, desc, icon) in enumerate(personas):
        with cols[i]:
            is_active = st.session_state.persona_type == key
            
            st.markdown(f"""
            <div style="text-align:center;">
                <div class="persona-avatar">
                    <div class="persona-icon {key}"><i class="{icon}" style="color:#fff;"></i></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"{'[ACTIVE] ' if is_active else ''}{name}", key=f"p_{key}", type="primary" if is_active else "secondary", use_container_width=True):
                st.session_state.persona_type = key
                st.session_state.show_translation = False
                st.rerun()
            
            st.markdown(f"<p style='text-align:center;color:rgba(255,255,255,0.5);font-size:0.8rem;margin-top:8px;'>{desc}</p>", unsafe_allow_html=True)
            
            if is_active:
                st.markdown("<div style='text-align:center;'><span class='active-tag'><i class='ri-checkbox-circle-fill'></i> Active</span></div>", unsafe_allow_html=True)

def render_translator():
    st.markdown("---")
    st.markdown("""
    <div class="section-hdr">
        <div class="sec-icon teal"><i class="ri-translate-2" style="color:#fff;"></i></div>
        <div><h2 class="sec-title">Slang Translator</h2><p class="sec-sub">Transform any English phrase into authentic Bengaluru expressions</p></div>
    </div>
    """, unsafe_allow_html=True)
    
    translator = SlangTranslator()
    persona = get_persona_by_type(st.session_state.persona_type)
    
    st.markdown("<p style='color:rgba(255,255,255,0.7);font-weight:600;margin-bottom:14px;'><i class='ri-magic-line' style='margin-right:8px;color:#00ffcc;'></i>Quick phrases:</p>", unsafe_allow_html=True)
    
    phrases = [
        ["I will be late", "This is too expensive", "Where is the food?", "Great job!"],
        ["I'm stuck in traffic", "How are you?", "I'm hungry", "Let's meet"],
        ["Thank you so much", "See you tomorrow", "I need help", "What happened?"]
    ]
    
    for row in phrases:
        cols = st.columns(4)
        for i, phrase in enumerate(row):
            with cols[i]:
                if st.button(phrase, key=f"q_{phrase[:8]}", use_container_width=True):
                    st.session_state.translator_input = phrase
                    st.rerun()
    
    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)
    
    user_input = st.text_area("Enter phrase", value=st.session_state.translator_input, height=120, 
                              placeholder="Type any English phrase... greetings, questions, feelings, anything!", label_visibility="collapsed")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        translate_btn = st.button("Translate Now", type="primary", use_container_width=True)
    
    if translate_btn and user_input.strip():
        ctx = "general"
        low = user_input.lower()
        if any(w in low for w in ["late", "traffic", "stuck", "auto", "cab"]): ctx = "traffic"
        elif any(w in low for w in ["food", "eat", "hungry", "lunch", "coffee"]): ctx = "food"
        elif any(w in low for w in ["work", "office", "meeting", "deadline"]): ctx = "work"
        
        result = translator.translate_phrase(user_input, ctx, st.session_state.persona_type)
        st.session_state.translation_result = result
        st.session_state.show_translation = True
        st.session_state.translator_input = user_input
        
        p_class = st.session_state.persona_type
        p_icon = "ri-user-star-line" if p_class == "freshie" else "ri-code-box-line" if p_class == "techie" else "ri-home-smile-line"
        
        st.markdown(f"""
        <div class="response-card {p_class}">
            <div class="resp-text">{result}</div>
            <div class="resp-meta"><i class="{p_icon}"></i><span>Translated by {persona.persona_name}</span>
            <span style="margin-left:auto;font-size:0.7rem;"><i class="ri-time-line"></i> {datetime.now().strftime('%H:%M:%S')}</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.toast("Translation complete!")
    
    elif st.session_state.show_translation and st.session_state.translation_result:
        p_class = st.session_state.persona_type
        p_icon = "ri-user-star-line" if p_class == "freshie" else "ri-code-box-line" if p_class == "techie" else "ri-home-smile-line"
        st.markdown(f"""
        <div class="response-card {p_class}">
            <div class="resp-text">{st.session_state.translation_result}</div>
            <div class="resp-meta"><i class="{p_icon}"></i><span>Translated by {persona.persona_name}</span></div>
        </div>
        """, unsafe_allow_html=True)

def render_gallery():
    # Removed gallery section - images were not accurate
    # To add real Bengaluru images, manually download and save to assets folder
    pass

def render_metrics():
    weather = get_weather()
    traffic = get_traffic()
    chaos = TrafficEngine().predict_commute_chaos(weather)
    surge = TripCalculator()._calculate_real_surge_multiplier()
    
    st.markdown("---")
    st.markdown("""
    <div class="section-hdr">
        <div class="sec-icon orange"><i class="ri-pulse-line" style="color:#fff;"></i></div>
        <div><h2 class="sec-title">Live City Pulse</h2><p class="sec-sub">Real-time conditions affecting your Bengaluru experience</p></div>
    </div>
    """, unsafe_allow_html=True)
    
    cols = st.columns(4)
    with cols[0]: st.metric("Temperature", f"{weather['temperature']}°C", f"{'Raining' if weather['is_raining'] else 'Clear'}")
    with cols[1]: st.metric("Chaos Level", f"{chaos['chaos_score']}/10", chaos['chaos_level'])
    with cols[2]: st.metric("Wind Speed", f"{weather['wind_speed']} km/h", f"Humidity: {weather['humidity']:.0f}%")
    with cols[3]: st.metric("Surge Price", f"{surge}x", f"Traffic: {traffic['risk_level']}")
    
    if chaos['recommendation']:
        st.info(chaos['recommendation'])

def render_features():
    st.markdown("---")
    st.markdown("""
    <div class="section-hdr">
        <div class="sec-icon blue"><i class="ri-tools-line" style="color:#fff;"></i></div>
        <div><h2 class="sec-title">Survival Tools</h2><p class="sec-sub">Essential utilities for navigating Bengaluru like a pro</p></div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("Fare Calculator", expanded=False):
            st.markdown("<span class='feature-icon fare'><i class='ri-money-rupee-circle-line' style='color:#fff;'></i></span> **Calculate Fair Prices**", unsafe_allow_html=True)
            locs = ['Silk Board', 'Indiranagar', 'Koramangala', 'Airport', 'Electronic City', 'Whitefield', 'Marathahalli', 'BTM Layout', 'HSR Layout', 'MG Road']
            c1, c2 = st.columns(2)
            with c1: origin = st.selectbox("From", locs, key="f_from")
            with c2: dest = st.selectbox("To", locs, index=2, key="f_to")
            vehicle = st.radio("Vehicle", ["Auto", "Cab", "Bike"], horizontal=True, key="f_v")
            
            if st.button("Calculate", key="f_calc", type="primary"):
                coords = {'Silk Board': (12.9177, 77.6226), 'Indiranagar': (12.9719, 77.6412), 'Koramangala': (12.9352, 77.6245),
                         'Airport': (13.1986, 77.7066), 'Electronic City': (12.8440, 77.6619), 'Whitefield': (12.9698, 77.7500),
                         'Marathahalli': (12.9591, 77.6974), 'BTM Layout': (12.9165, 77.6101), 'HSR Layout': (12.9082, 77.6476), 'MG Road': (12.9716, 77.5946)}
                from haversine import haversine, Unit
                dist = haversine(coords[origin], coords[dest], unit=Unit.KILOMETERS)
                base = 30 if dist <= 2 else 30 + (dist - 2) * 15
                mult = {"Auto": 1.0, "Cab": 1.4, "Bike": 0.6}
                fare = base * mult[vehicle]
                surge = TripCalculator()._calculate_real_surge_multiplier()
                st.success(f"Fair Price: Rs.{fare:.0f}")
                st.info(f"With {surge}x surge: Rs.{fare * surge:.0f}")
                st.caption(f"Distance: {dist:.1f} km")
        
        with st.expander("Food Recommendations", expanded=False):
            st.markdown("<span class='feature-icon food'><i class='ri-restaurant-2-line' style='color:#fff;'></i></span> **Local Food Guide**", unsafe_allow_html=True)
            weather = get_weather()
            persona = get_persona_by_type(st.session_state.persona_type)
            st.success(persona.get_food_recommendation(weather_data=weather))
            if weather['is_raining']: st.info("Perfect for hot chai and pakoras!")
            elif weather['temperature'] > 28: st.warning("Stay hydrated! Try tender coconut.")
            else: st.info("Great weather for street food!")
            st.markdown("""
            **Must-Try Spots:**
            - **CTR** - Legendary benne dosa
            - **Vidyarthi Bhavan** - Crispy masala dosa
            - **MTR** - Traditional South Indian
            - **Rameshwaram Cafe** - Filter coffee
            - **Corner House** - DBC ice cream
            - **Third Wave Coffee** - Artisan brews
            """)
    
    with col2:
        with st.expander("Vibe Radar", expanded=False):
            st.markdown("<span class='feature-icon vibe'><i class='ri-radar-line' style='color:#fff;'></i></span> **Area Vibe Check**", unsafe_allow_html=True)
            weather = get_weather()
            vibe = VibeRadarEngine()
            loc = st.selectbox("Location", ["Koramangala", "Indiranagar", "Whitefield", "Electronic City", "HSR Layout"], key="v_loc")
            metrics = vibe.calculate_vibe_metrics(weather_data=weather, location=loc, persona_type=st.session_state.persona_type)
            c1, c2 = st.columns(2)
            with c1:
                st.metric("Traffic Stress", f"{metrics['Traffic Stress']:.0f}%")
                st.metric("Wallet Damage", f"{metrics['Wallet Damage']:.0f}%")
            with c2:
                st.metric("Food Joy", f"{metrics['Food Joy']:.0f}%")
                st.metric("Weather Chaos", f"{metrics['Weather Chaos']:.0f}%")
            st.info(vibe.get_vibe_interpretation(metrics, st.session_state.persona_type))
        
        with st.expander("Local Wisdom", expanded=False):
            st.markdown("<span class='feature-icon wisdom'><i class='ri-lightbulb-flash-line' style='color:#fff;'></i></span> **Bengaluru Wisdom**", unsafe_allow_html=True)
            if st.button("Get Random Wisdom", key="w_btn", use_container_width=True):
                st.info(SlangTranslator().get_random_bengaluru_wisdom())
            st.markdown("""
            **Essential Kannada:**
            - **Sakkath** - Awesome/Amazing
            - **Macha/Maga** - Friend/Buddy
            - **Oota** - Food/Meal
            - **Swalpa adjust maadi** - Please adjust
            - **Guru** - Respectful friend
            - **Hogi banni** - Goodbye
            - **Chennagide** - It's good
            - **Hasivu** - Hungry
            - **Bega baa** - Come quickly
            - **Enu vishaya?** - What's up?
            """)

def render_about():
    st.markdown("---")
    st.markdown("""
    <div class="section-hdr">
        <div class="sec-icon yellow"><i class="ri-information-line" style="color:#fff;"></i></div>
        <div><h2 class="sec-title">About This Guide</h2><p class="sec-sub">Everything you need to survive in Bengaluru</p></div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:#00ffcc;margin-bottom:12px;"><i class="ri-map-pin-2-line" style="margin-right:8px;"></i>Why Bengaluru?</h3>
            <p style="color:rgba(255,255,255,0.7);line-height:1.8;">
                Bengaluru, the Silicon Valley of India, is home to 12+ million people, 
                thousands of startups, and the most unpredictable traffic. This guide 
                helps you navigate with local wisdom and real-time data.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:#ff0080;margin-bottom:12px;"><i class="ri-robot-line" style="margin-right:8px;"></i>How It Works</h3>
            <p style="color:rgba(255,255,255,0.7);line-height:1.8;">
                Our AI-powered translator converts English to authentic Bengaluru 
                expressions. Combined with real-time weather and traffic data, 
                you'll always know what to say and when to leave!
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
    
    stats = [("12M+", "Population", "ri-group-line", "#00ffcc"), ("150+", "Phrases", "ri-translate-2", "#ff0080"), 
             ("24/7", "Live Data", "ri-pulse-line", "#a855f7"), ("3", "Personas", "ri-user-star-line", "#ffcc00")]
    
    cols = st.columns(4)
    for i, (val, lbl, ico, clr) in enumerate(stats):
        with cols[i]:
            st.markdown(f"""
            <div style="text-align:center;padding:22px;background:linear-gradient(135deg,rgba(255,255,255,0.06),rgba(255,255,255,0.02));border-radius:18px;border:1px solid rgba(255,255,255,0.1);transition:all 0.4s;">
                <i class="{ico}" style="font-size:2rem;color:{clr};display:block;margin-bottom:10px;"></i>
                <div style="font-family:'Space Grotesk';font-size:2rem;font-weight:700;color:#fff;">{val}</div>
                <div style="font-size:0.75rem;color:rgba(255,255,255,0.5);text-transform:uppercase;letter-spacing:1px;">{lbl}</div>
            </div>
            """, unsafe_allow_html=True)

def render_footer():
    st.markdown("""
    <div class="footer-area">
        <div class="footer-logo">Namma Bengaluru Survival Guide</div>
        <p class="footer-txt">
            Real-time data powered by Open-Meteo API<br>
            Built with Streamlit | Designed for Bengaluru survivors
        </p>
        <div style="margin-top:15px;">
            <span style="color:rgba(255,255,255,0.35);font-size:0.8rem;">
                Made with <i class="ri-heart-fill" style="color:#ff0080;"></i> in Bengaluru
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def main():
    render_hero()
    render_personas()
    render_translator()
    render_metrics()
    render_features()
    render_about()
    render_footer()

if __name__ == "__main__":
    main()