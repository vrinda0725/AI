
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).resolve().parent
DASHBOARD_PATH = BASE_DIR / "app" / "dashboard.html"

st.set_page_config(
    page_title="Energy Detection System",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if not DASHBOARD_PATH.exists():
    st.error("Dashboard file not found.")
    st.stop()

dashboard_html = DASHBOARD_PATH.read_text(encoding="utf-8")

components.html(
    dashboard_html,
    height=1500,
    scrolling=True
)
