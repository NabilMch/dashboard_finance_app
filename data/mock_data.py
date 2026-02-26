import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

@st.cache_data
def get_dashboard_data():
    """Génère et retourne les données financières pour la démonstration."""
    dates = pd.date_range(end=datetime.today(), periods=90)
    
    # Évolution de la valeur du portefeuille avec une tendance haussière bruitée
    trend = np.linspace(80000, 125000, 90)
    noise = np.random.normal(0, 1500, 90)
    
    df_trend = pd.DataFrame({
        'Date': dates,
        'Valeur': trend + noise
    })
    
    # Données d'allocation d'actifs
    df_assets = pd.DataFrame({
        'Actif': ['Actions (S&P 500)', 'Crypto (BTC, ETH)', 'Immobilier', 'Obligations', 'Liquidités'],
        'Allocation': [40, 25, 20, 10, 5]
    })
    
    return df_trend, df_assets
