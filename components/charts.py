import streamlit as st
import plotly.express as px

def render_portfolio_growth_chart(df_trend):
    """Génère et affiche le graphique d'évolution du portefeuille."""
    fig_area = px.area(
        df_trend, 
        x='Date', 
        y='Valeur',
        color_discrete_sequence=['#8b5cf6'], # Accent Violet Néon
        title="Croissance du Portefeuille (90 Derniers Jours)"
    )
    
    # Thème transparent & customisation Plotly
    fig_area.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=40, b=0),
        title_font=dict(family="Inter", size=18, color="#0f172a"),
        xaxis=dict(showgrid=False, color="#475569", title=""),
        yaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.05)", color="#475569", title=""),
        font=dict(family="Inter")
    )
    
    # Remplissage sous la courbe avec dégradé (simulation via Plotly opacity)
    fig_area.update_traces(fillcolor='rgba(139, 92, 246, 0.2)', line=dict(width=3))
    
    st.plotly_chart(fig_area, width="stretch")

def render_asset_allocation_chart(df_assets):
    """Génère et affiche le graphique d'allocation d'actifs."""
    fig_pie = px.pie(
        df_assets, 
        values='Allocation', 
        names='Actif', 
        hole=0.75,
        title="Allocation",
        color_discrete_sequence=['#8b5cf6', '#3b82f6', '#0ea5e9', '#10b981', '#f59e0b']
    )
    
    fig_pie.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=40, b=0),
        showlegend=False, # Désactiver la légende par défaut
        title_font=dict(family="Inter", size=18, color="#0f172a"),
        font=dict(family="Inter")
    )
    
    # Effet au centre du donut
    fig_pie.add_annotation(text="<b>100%</b>", x=0.5, y=0.5, font_size=24, font_family="Inter", showarrow=False, font_color="#0f172a")
    
    # Contour des parts
    fig_pie.update_traces(marker=dict(line=dict(color='#f1f5f9', width=2)))
    
    st.plotly_chart(fig_pie, width="stretch")

def render_charts_section(df_trend, df_assets):
    """Affiche la section complète des graphiques."""
    st.markdown("<h3 style='margin-bottom: 1rem; font-weight: 600;'>Analyses de Marché</h3>", unsafe_allow_html=True)
    
    col_chart1, col_chart2 = st.columns([2, 1])

    with col_chart1:
        render_portfolio_growth_chart(df_trend)

    with col_chart2:
        render_asset_allocation_chart(df_assets)
