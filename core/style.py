import streamlit as st

def load_css():
    """Charge les styles CSS personnalisés pour l'application."""
    st.markdown("""
        <style>
        /* Importer une police moderne */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

        /* Réinitialisation de base et Light Mode global */
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            background-color: #f8fafc; /* Fond clair de base */
            color: #0f172a;
        }

        /* Effet de fond subtil */
        .stApp {
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(139, 92, 246, 0.08), transparent 25%),
                radial-gradient(circle at 85% 30%, rgba(59, 130, 246, 0.08), transparent 25%);
            background-color: #f1f5f9; /* Gris très clair */
        }

        /* 1. Suppression des éléments natifs (Hamburger, Footer, Header Streamlit) */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* 2. Barre de Navigation Custom */
        .custom-navbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 2rem;
            background: rgba(255, 255, 255, 0.6);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(0, 0, 0, 0.05);
            margin-top: -3.5rem; /* Ajustement pour remonter la barre */
            margin-bottom: 2rem;
            border-radius: 0 0 16px 16px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.05);
            position: sticky;
            top: 0;
            z-index: 999;
        }

        .custom-navbar h1 {
            margin: 0;
            font-size: 1.6rem;
            font-weight: 700;
            background: linear-gradient(90deg, #8b5cf6, #3b82f6); /* Dégradé Néon Violet -> Bleu */
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .nav-links {
            display: flex;
            gap: 25px;
        }
        
        .nav-links span {
            cursor: pointer;
            font-weight: 600;
            font-size: 0.95rem;
            color: #475569;
            transition: all 0.3s ease;
        }
        
        .nav-links span:hover {
            color: #a78bfa; /* Accent violet clair au survol */
            text-shadow: 0 0 8px rgba(139, 92, 246, 0.6);
        }

        /* 3. Esthétique Glassmorphism pour les cartes Streamlit Metric */
        div[data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.6);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.9);
            border-radius: 12px;
            padding: 20px 15px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
        }

        div[data-testid="stMetric"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px 0 rgba(139, 92, 246, 0.15);
            border-color: rgba(139, 92, 246, 0.3);
        }

        div[data-testid="stMetricValue"] {
            color: #0f172a !important;
            font-weight: 700;
            font-size: 2rem;
        }

        div[data-testid="stMetricLabel"] {
            color: #475569 !important;
            font-weight: 600;
            font-size: 0.9rem;
            margin-bottom: 5px;
        }
        
        /* Personnalisation de la couleur du texte et des titres normaux */
        h2, h3, h4, p, div {
            color: #0f172a;
        }
        
        /* Container Glassmorphism générique si on utilise des markdown wrappers */
        .glass-panel {
            background: rgba(255, 255, 255, 0.6);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.8);
            border-radius: 16px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        }
        </style>
    """, unsafe_allow_html=True)
