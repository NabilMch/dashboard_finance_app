import streamlit as st

def setup_page():
    """Configure les paramètres de base de la page web Streamlit."""
    st.set_page_config(
        page_title="Nexus Finance | Dashboard",
        page_icon="🌌",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
