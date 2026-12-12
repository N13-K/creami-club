"""Streamlit entrypoint for The Creami Club's self-contained recipe app."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="The Creami Club",
    page_icon="🍦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Keep the responsive app close to the edges of the phone's viewport.
st.markdown(
    """<style>
    .block-container {padding: .5rem; max-width: none;}
    .stMainBlockContainer {padding: .5rem; max-width: none;}
    iframe[title="streamlit.components.v1.html"] {
        height: calc(100dvh - 5rem);
        min-height: 600px;
        width: 100%;
    }
    @media (max-width: 700px) {
        .block-container, .stMainBlockContainer {padding: .25rem;}
    }
    </style>""",
    unsafe_allow_html=True,
)

app_html = Path(__file__).with_name("creami-club.html").read_text(encoding="utf-8")
components.html(app_html, height=1000, scrolling=True)
