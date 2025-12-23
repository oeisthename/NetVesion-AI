import streamlit as st
import pandas as pd
import time
import plotly.express as px
from datetime import datetime

# Import Modules
import config
import data_engine
import views
from ai_engine import AISecurityModel

# 1. Setup
config.setup_page()

# 2. Data Loading
if 'df' not in st.session_state:
    st.session_state.df = data_engine.generate_simulation_data(3000)

df = st.session_state.df

# 3. Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2313/2313451.png", width=80)
    st.title("COMMAND CENTER")
    st.markdown("---")

    # 1. CALCUL de l'état d'alerte
    attack_count_sidebar = df['Label_Attack'].sum()

    # 2. LOCALISATION DE L'ATTAQUE LA PLUS RÉCENTE
    # On filtre le DataFrame pour obtenir uniquement les incidents (Label_Attack == 1)
    attack_records = df[df['Label_Attack'] == 1]

    # Si des incidents existent, on prend le dernier (le plus récent)
    if not attack_records.empty:
        latest_attack_location = attack_records['Location'].iloc[-1]
    else:
        latest_attack_location = "Réseau Sain (Marrakech)" # Localisation par défaut

    # 3. AFFICHAGE DES NOTIFICATIONS

    st.sidebar.subheader("Notifications")
    phone = st.sidebar.text_input("Numéro du Technicien", "+212 6...")

    # On utilise la variable corrigée 'attack_count_sidebar'
    if attack_count_sidebar > 0 and phone:
        if st.sidebar.button("📨 Envoyer Alerte SMS"):
            st.toast(f"SMS envoyé à {phone} : 'URGENT - Intrusion fibre détectée à {latest_attack_location}'", icon="📲")
    
    # Upload
    uploaded = st.file_uploader("Upload Logs (CSV)", type="csv")
    if uploaded:
        try:
            st.session_state.df = pd.read_csv(uploaded)
            st.success("Custom Data Loaded")
            df = st.session_state.df # Update local var
        except:
            st.error("Invalid File")
            
    nav = st.radio("Modules", ["📡 Live Dashboard", "🗺️ Geo-Location", "🧠 AI Forensics", "📝 Data Explorer"])

# 4. Routing
if nav == "📡 Live Dashboard":
    st.title("📡 REAL-TIME MONITORING")
    views.render_kpi(df)
    views.render_live_graph(df)
    
    # Correlation Graph
    st.subheader("Diagnostics")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.scatter(df, x='Rx_Power_dBm', y='SNR_dB', color='Label_Attack', 
                         title="Power vs SNR", color_continuous_scale=['green', 'red'])
        fig.update_layout(plot_bgcolor='#111', paper_bgcolor='#111', font_color='#fff')
        st.plotly_chart(fig, use_container_width=True)
    # ... (Dans la section if nav == "📡 Live Dashboard":)

    # 1. D'abord, on CALCULE la variable manquante
    attack_count = df['Label_Attack'].sum()

    # 2. Maintenant la condition va fonctionner
    if attack_count > 0:
        st.error(f"⚠️ ALERTE ACTIVE : {attack_count} Intrusions en cours !")
        
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.markdown("**Action Recommandée :** Isoler le port du NRO vers la Zone C immédiatement.")
        with col_b:
            # On vérifie que le module time est importé, sinon ajoutez 'import time' tout en haut
            if st.button("🔴 COUPER LA LIGNE (KILL SWITCH)"):
                with st.spinner("Envoi de la commande SNMP au routeur..."):
                    time.sleep(2)
                    st.success("LIGNE COUPÉE AVEC SUCCÈS. Le pirate est déconnecté.")
                    st.toast("Protocole de défense activé", icon="🔒")

elif nav == "🗺️ Geo-Location":
    st.title("🗺️ GEOSPATIAL THREAT MAP")
    show_threats = st.checkbox("🚨 Show Threats Only")
    views.render_map(df, show_threats)

elif nav == "🧠 AI Forensics":
    st.title("🧠 ARTIFICIAL INTELLIGENCE CORE")
    st.markdown('<div class="alert-box">AI MODEL TRAINING INTERFACE</div>', unsafe_allow_html=True)
    
    features = st.multiselect("Select Features", 
                              ['Rx_Power_dBm', 'SNR_dB', 'Laser_Bias_mA', 'Temperature_C', 'Packet_Loss_Rate'],
                              default=['Rx_Power_dBm', 'SNR_dB', 'Packet_Loss_Rate'])
    
    if st.button("🚀 TRAIN MODEL"):
        ai = AISecurityModel()
        with st.spinner("Training Neural Networks..."):
            time.sleep(1)
            acc = ai.train(df, features)
            
        st.success(f"MODEL ACCURACY: {acc*100:.2f}%")
        
        # Display Confusion Matrix
        fig_cm = px.imshow(ai.confusion_matrix, text_auto=True, color_continuous_scale='RdBu_r',
                           title="Confusion Matrix")
        fig_cm.update_layout(plot_bgcolor='#111', paper_bgcolor='#111', font_color='#fff')
        st.plotly_chart(fig_cm, use_container_width=True)
        
        # Display Feature Importance
        fig_imp = px.bar(ai.feature_importance, x='Importance', y='Feature', orientation='h',
                         title="AI Decision Factors", color='Importance')
        fig_imp.update_layout(plot_bgcolor='#111', paper_bgcolor='#111', font_color='#fff')
        st.plotly_chart(fig_imp, use_container_width=True)

elif nav == "📝 Data Explorer":
    st.title("📝 SYSTEM LOGS")
    st.dataframe(df, use_container_width=True, height=600)
    st.download_button("📥 DOWNLOAD LOGS", df.to_csv(index=False), "optical_logs.csv")


# Report GEN
from fpdf import FPDF
import base64

def generate_pdf_report(df_attack):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="RAPPORT D'INCIDENT DE SÉCURITÉ OPTIQUE", ln=1, align='C')
    pdf.set_font("Arial", size=10)
    pdf.cell(200, 10, txt=f"Généré le : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=1, align='C')
    pdf.ln(10)
    
    # Body
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Nombre d'intrusions détectées : {len(df_attack)}", ln=1)
    pdf.cell(200, 10, txt=f"Zone Compromise : {df_attack['Zone_ID'].iloc[0] if not df_attack.empty else 'N/A'}", ln=1)
    pdf.cell(200, 10, txt=f"Niveau de menace : CRITIQUE", ln=1)
    pdf.ln(10)
    
    # Table Header
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(70, 10, 'Timestamp', 1, 0, 'C', 1)
    pdf.cell(40, 10, 'Puissance (dBm)', 1, 0, 'C', 1)
    pdf.cell(40, 10, 'SNR (dB)', 1, 0, 'C', 1)
    pdf.cell(50, 10, 'Localisation', 1, 1, 'C', 1)
    
    # Table Rows (Top 10 incidents)
    for index, row in df_attack.iterrows():
        pdf.cell(70, 10, str(row['Timestamp']), 1)
        pdf.cell(40, 10, str(row['Rx_Power_dBm']), 1)
        pdf.cell(40, 10, str(row['SNR_dB']), 1)
        pdf.cell(50, 10, str(row['Location'])[:20], 1, 1)
        
    return pdf.output(dest='S').encode('latin-1')

# DANS VOTRE CODE STREAMLIT (Module Live Dashboard ou Data Explorer)
if st.button("📄 GÉNÉRER RAPPORT OFFICIEL"):
    attacks = df[df['Label_Attack'] == 1]
    if not attacks.empty:
        pdf_bytes = generate_pdf_report(attacks)
        b64 = base64.b64encode(pdf_bytes).decode()
        href = f'<a href="data:application/octet-stream;base64,{b64}" download="Rapport_Incident_Secret_Defense.pdf">CLIQUEZ POUR TÉLÉCHARGER LE PDF</a>'
        st.markdown(href, unsafe_allow_html=True)
    else:
        st.warning("Aucune attaque à signaler.")