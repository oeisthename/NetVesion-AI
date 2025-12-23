import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_simulation_data(rows=5000):
    start_time = datetime.now() - timedelta(minutes=rows)
    timestamps = [start_time + timedelta(minutes=i) for i in range(rows)]
    
    zones = ['Zone_A', 'Zone_B', 'Zone_C', 'Zone_D']
    zone_map = {
        'Zone_A': {'lat': 32.3125, 'lon': -9.2468, 'name': 'Port (Indus)'},
        'Zone_B': {'lat': 32.3040, 'lon': -9.2190, 'name': 'Hospital (Crit)'},
        'Zone_C': {'lat': 32.2750, 'lon': -9.2280, 'name': 'Gare ONCF (Public)'},
        'Zone_D': {'lat': 32.2930, 'lon': -9.2350, 'name': 'Wilaya (Admin)'}
    }
    
    data = []
    
    for i, ts in enumerate(timestamps):
        z_id = np.random.choice(zones)
        z_info = zone_map[z_id]
        
        # Physics
        temp_env = np.random.normal(25, 5)
        laser_bias = np.random.normal(45, 0.5)
        
        # Attack Logic (Zone C)
        is_attack = 0
        tap_loss = 0
        if z_id == 'Zone_C' and np.random.random() < 0.05:
            is_attack = 1
            tap_loss = np.random.normal(12, 1)
            
        fiber_loss = 2.5 + (0.2 * np.random.uniform(5, 7))
        rx_power = 5.0 - fiber_loss - tap_loss + np.random.normal(0, 0.1)
        
        snr = rx_power + 40
        if is_attack: snr -= 15
        
        packet_loss = 0.001
        if is_attack: packet_loss = np.random.uniform(1.5, 5.0)
        
        data.append({
            'Timestamp': ts,
            'Zone_ID': z_id,
            'Location': z_info['name'],
            'Latitude': z_info['lat'] + np.random.normal(0, 0.001),
            'Longitude': z_info['lon'] + np.random.normal(0, 0.001),
            'Rx_Power_dBm': round(rx_power, 2),
            'SNR_dB': round(snr, 2),
            'Laser_Bias_mA': round(laser_bias, 2),
            'Temperature_C': round(temp_env, 1),
            'Packet_Loss_Rate': round(packet_loss, 4),
            'Label_Attack': is_attack
        })
        
    return pd.DataFrame(data)