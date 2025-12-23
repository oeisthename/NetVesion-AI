import streamlit as st

def setup_page():
    st.set_page_config(
        page_title="OPTICAL SENTINEL | Cyber-Defense",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # CSS Cyberpunk / Dark Ops
    st.markdown("""
    <style>
        .stApp { background-color: #050505; color: #e0e0e0; }
        
        div[data-testid="stMetric"] {
            background-color: #111;
            border: 1px solid #333;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 255, 0, 0.1);
        }
        
        h1, h2, h3 { color: #00ff00; font-family: 'Courier New', monospace; }
        
        .stButton>button {
            background-color: #003300; color: #00ff00;
            border: 1px solid #00ff00; font-family: 'Courier New', monospace;
        }
        .stButton>button:hover { background-color: #00ff00; color: #000; }
        
        .alert-box {
            padding: 15px; background-color: rgba(255, 0, 0, 0.2);
            border-left: 5px solid red; color: #ff9999;
            font-family: monospace; margin-bottom: 20px;
        }
    </style>
    """, unsafe_allow_html=True)