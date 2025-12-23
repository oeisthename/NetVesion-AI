import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

def render_kpi(df):
    k1, k2, k3, k4 = st.columns(4)
    current_pwr = df['Rx_Power_dBm'].iloc[-1]
    attacks = df['Label_Attack'].sum()
    
    k1.metric("Live Signal", f"{current_pwr} dBm", delta="-0.5")
    k2.metric("Network SNR", f"{df['SNR_dB'].mean():.1f} dB")
    k3.metric("Intrusions", f"{attacks}", delta="CRITICAL" if attacks > 0 else "SAFE", delta_color="inverse")
    k4.metric("Hardware", "OPTIMAL", delta="Laser OK")

def render_live_graph(df):
    zone = st.selectbox("Select Zone", df['Zone_ID'].unique())
    z_data = df[df['Zone_ID'] == zone]
    
    fig = px.line(z_data, x='Timestamp', y='Rx_Power_dBm', title=f'Live Power - {zone}',
                  color_discrete_sequence=['#00ff00'])
    
    attacks = z_data[z_data['Label_Attack'] == 1]
    fig.add_trace(go.Scatter(x=attacks['Timestamp'], y=attacks['Rx_Power_dBm'], 
                             mode='markers', name='ATTACK', marker=dict(color='red', size=10, symbol='x')))
    
    fig.update_layout(plot_bgcolor='#0e0e0e', paper_bgcolor='#0e0e0e', font_color='#fff')
    st.plotly_chart(fig, use_container_width=True)

def render_map(df, show_threats):
    data = df[df['Label_Attack'] == 1] if show_threats else df.tail(500)
    m = folium.Map(location=[32.2930, -9.2350], zoom_start=13, tiles="CartoDB dark_matter")
    
    for _, row in data.iterrows():
        color = '#ff0000' if row['Label_Attack'] == 1 else '#00ff00'
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=6 if row['Label_Attack'] else 3,
            color=color, fill=True, fill_color=color, fill_opacity=0.7,
            popup=f"Power: {row['Rx_Power_dBm']} dBm"
        ).add_to(m)
        
    st_folium(m, width=1400, height=600)