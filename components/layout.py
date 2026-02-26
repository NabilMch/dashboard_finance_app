import streamlit as st

def render_navbar():
    """Génère la barre de navigation custom."""
    st.markdown("""
        <div class="custom-navbar">
            <h1>Nexus</h1>
            <div class="nav-links">
                <span>Dashboard</span>
                <span>Portefeuille</span>
                <span>Analyses</span>
                <span>Paramètres</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_metrics_section():
    """Affiche la section des métriques clés."""
    st.markdown("<h3 style='margin-bottom: 1rem; font-weight: 600;'>Aperçu Financier</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="Valeur Nette", value="$125,430.20", delta="+5.2% (Ce mois)")
    with col2:
        st.metric(label="Revenu Passif Mensuel", value="$1,240.00", delta="+120.50 (+10.8%)")
    with col3:
        st.metric(label="Capital Investi", value="$95,000.00", delta="-2.0% (Retraits)", delta_color="normal")
    with col4:
        st.metric(label="Objectif Annuel", value="85%", delta="En bonne voie", delta_color="off")

    st.markdown("<br><br>", unsafe_allow_html=True)
