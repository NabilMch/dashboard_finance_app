import streamlit as st

# Configuration de la page doit être le premier appel Streamlit
from core.config import setup_page
setup_page()

from core.style import load_css
from components.layout import render_navbar, render_metrics_section
from components.charts import render_charts_section
from data.mock_data import get_dashboard_data

def main():
    # 1. Charger le CSS personnalisé
    load_css()
    
    # 2. Afficher la barre de navigation
    render_navbar()

    # 3. Charger les données
    df_trend, df_assets = get_dashboard_data()

    # 4. Afficher les sections du dashboard
    render_metrics_section()
    render_charts_section(df_trend, df_assets)

if __name__ == "__main__":
    main()
