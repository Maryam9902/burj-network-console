import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="BURJ — Network Intelligence Console",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    margin: 0 !important;
    padding: 0 !important;
    background: #02060b !important;
    overflow: hidden !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stSidebar"], footer {
    display: none !important;
}
.block-container {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}
iframe {
    display: block !important;
    border: 0 !important;
}
</style>
""", unsafe_allow_html=True)

html_file = Path(__file__).with_name("burj_ui_enhanced.html")
html_code = html_file.read_text(encoding="utf-8")
components.html(html_code, height=940, scrolling=False)
