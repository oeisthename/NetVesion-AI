# 🛡️ Optical Sentinel - Cyber-Defense System

## 📋 Non-Technical Summary

**Optical Sentinel** is a real-time security monitoring system designed to protect optical fiber networks from physical intrusions and cyber attacks. Think of it as a "security guard" for fiber optic cables that:

- **Watches** your network 24/7, monitoring signal strength, quality, and performance
- **Detects** suspicious activities or physical tampering (like someone trying to tap into your fiber cables)
- **Alerts** technicians immediately via SMS when threats are detected
- **Shows** exactly where problems are happening on an interactive map
- **Uses** artificial intelligence to learn patterns and improve threat detection over time
- **Generates** official security reports automatically

The system is specifically designed for monitoring critical infrastructure in Marrakech, including ports, hospitals, train stations, and government facilities. When someone tries to physically intercept or damage fiber optic cables, the system immediately detects the change in signal quality and alerts security teams, allowing them to respond quickly and prevent data breaches.

---

## 🔧 Technical Overview

**Optical Sentinel** is a Python-based web application built with Streamlit that provides real-time monitoring, threat detection, and incident response capabilities for optical fiber networks. The system combines data analytics, machine learning, and geospatial visualization to create a comprehensive security operations center (SOC) interface.

### Key Components

- **Real-time Dashboard**: Live monitoring of network metrics (signal power, SNR, packet loss)
- **Geospatial Threat Map**: Interactive map showing network nodes and detected threats
- **AI Forensics Engine**: Machine learning model (Random Forest) for automated attack detection
- **Data Engine**: Simulation and processing of optical network telemetry data
- **Report Generator**: Automated PDF report generation for security incidents

---

## 🚀 Features

### 📡 Live Dashboard
- Real-time KPI monitoring (Signal Power, SNR, Intrusions, Hardware Status)
- Interactive time-series graphs showing signal quality over time
- Attack visualization with correlation analysis
- Emergency kill switch for immediate network isolation

### 🗺️ Geo-Location
- Interactive map showing all network nodes in Marrakech
- Threat filtering to show only compromised locations
- Color-coded markers (green = safe, red = attack detected)
- GPS coordinates for precise incident location

### 🧠 AI Forensics
- Machine learning model training interface
- Feature selection for custom model configuration
- Confusion matrix visualization
- Feature importance analysis
- Model accuracy reporting

### 📝 Data Explorer
- Full system logs viewer
- CSV data export functionality
- Custom data upload support

### 🔔 Alert System
- SMS notification capability
- Real-time threat alerts
- Location-based incident reporting

### 📄 Report Generation
- Automated PDF security incident reports
- Official documentation format
- Timestamp and location tracking

---

## 📦 Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Dependencies

Install required packages:

```bash
pip install streamlit
pip install pandas
pip install numpy
pip install plotly
pip install folium
pip install streamlit-folium
pip install scikit-learn
pip install fpdf
```

Or create a `requirements.txt` file:

```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.17.0
folium>=0.14.0
streamlit-folium>=0.15.0
scikit-learn>=1.3.0
fpdf>=2.5.0
```

Then install:

```bash
pip install -r requirements.txt
```

---

## 🎯 Usage

### Starting the Application

Run the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Navigation

Use the sidebar to navigate between modules:

1. **📡 Live Dashboard** - Real-time monitoring and diagnostics
2. **🗺️ Geo-Location** - Interactive threat map
3. **🧠 AI Forensics** - Machine learning model training
4. **📝 Data Explorer** - System logs and data management

### Uploading Custom Data

1. Click "Upload Logs (CSV)" in the sidebar
2. Select a CSV file with the following columns:
   - `Timestamp`
   - `Zone_ID`
   - `Location`
   - `Latitude`
   - `Longitude`
   - `Rx_Power_dBm`
   - `SNR_dB`
   - `Laser_Bias_mA`
   - `Temperature_C`
   - `Packet_Loss_Rate`
   - `Label_Attack`

### Training the AI Model

1. Navigate to **🧠 AI Forensics**
2. Select features to use for training
3. Click **🚀 TRAIN MODEL**
4. View accuracy metrics and feature importance

### Generating Reports

1. Navigate to **📡 Live Dashboard** or **📝 Data Explorer**
2. Click **📄 GÉNÉRER RAPPORT OFFICIEL**
3. Download the generated PDF report

---

## 📊 Data Structure

The system expects CSV data with the following schema:

| Column | Type | Description |
|--------|------|-------------|
| `Timestamp` | datetime | Time of measurement |
| `Zone_ID` | string | Network zone identifier (Zone_A, Zone_B, Zone_C, Zone_D) |
| `Location` | string | Human-readable location name |
| `Latitude` | float | GPS latitude coordinate |
| `Longitude` | float | GPS longitude coordinate |
| `Rx_Power_dBm` | float | Received optical power in dBm |
| `SNR_dB` | float | Signal-to-noise ratio in dB |
| `Laser_Bias_mA` | float | Laser bias current in milliamps |
| `Temperature_C` | float | Temperature in Celsius |
| `Packet_Loss_Rate` | float | Network packet loss percentage |
| `Label_Attack` | int | Binary label (0 = normal, 1 = attack detected) |

---

## 🏗️ Architecture

### Module Structure

```
project F_O/
├── app.py              # Main Streamlit application entry point
├── views.py            # UI rendering functions (KPIs, graphs, maps)
├── ai_engine.py        # Machine learning model (Random Forest)
├── data_engine.py      # Data simulation and processing
├── config.py           # Application configuration and styling
└── optical_network_marrakech.csv  # Sample dataset
```

### Key Classes

- **`AISecurityModel`**: Random Forest classifier for attack detection
  - `train()`: Trains the model on selected features
  - Returns accuracy, confusion matrix, and feature importance

### Key Functions

- **`generate_simulation_data()`**: Creates synthetic optical network telemetry
- **`render_kpi()`**: Displays key performance indicators
- **`render_live_graph()`**: Creates time-series visualizations
- **`render_map()`**: Generates interactive geospatial maps
- **`generate_pdf_report()`**: Creates security incident PDF reports

---

## 🔍 How It Works

### Attack Detection Logic

The system detects attacks by monitoring:

1. **Signal Power Drop**: Physical tapping causes measurable power loss
2. **SNR Degradation**: Signal quality decreases during interception
3. **Packet Loss Increase**: Network performance degrades during attacks
4. **Geographic Patterns**: Attacks are more likely in certain zones (e.g., Zone_C)

### Machine Learning Pipeline

1. **Feature Selection**: User selects relevant network metrics
2. **Data Splitting**: 70% training, 30% testing
3. **Model Training**: Random Forest classifier learns attack patterns
4. **Evaluation**: Accuracy, confusion matrix, and feature importance displayed

### Simulation Data

The `data_engine.py` module generates realistic optical network data:
- Normal operation: Random variations around baseline values
- Attack scenarios: Simulated physical tapping in Zone_C (5% probability)
- Physics-based modeling: Fiber loss, temperature effects, laser characteristics

---

## 🎨 UI/UX Features

- **Dark Theme**: Cyberpunk-inspired dark interface for SOC environments
- **Real-time Updates**: Live data refresh and visualization
- **Responsive Design**: Wide layout optimized for command center displays
- **Color Coding**: Green (safe) / Red (threat) visual indicators
- **Interactive Charts**: Plotly-powered zoomable, pannable graphs

---

## 🔐 Security Features

- **Kill Switch**: Emergency network isolation capability
- **SMS Alerts**: Real-time notification system
- **Incident Tracking**: Timestamped security event logging
- **Report Generation**: Official documentation for compliance

---

## 📍 Network Zones (Marrakech)

- **Zone_A**: Port (Industrial) - `31.6135°N, -8.0283°W`
- **Zone_B**: CHU Mohammed VI (Critical) - `31.6450°N, -8.0209°W`
- **Zone_C**: Gare ONCF (Public) - `31.6309°N, -8.0164°W`
- **Zone_D**: Wilaya (Administrative) - `31.6275°N, -7.9899°W`

---

## 🛠️ Development

### Adding New Features

1. **New Metrics**: Extend `data_engine.py` to include additional telemetry
2. **Custom Models**: Modify `ai_engine.py` to use different ML algorithms
3. **New Views**: Add rendering functions to `views.py`
4. **UI Pages**: Extend navigation in `app.py`

### Testing

The system uses simulated data by default. For production use:
- Replace `generate_simulation_data()` with real data ingestion
- Connect to actual network monitoring APIs
- Integrate with SNMP-enabled network equipment

---

## 📝 License

This project appears to be developed for educational/research purposes related to network security monitoring.

---

## 👥 Authors

Developed as part of the "2eme GTR" project (GTR = Génie des Télécommunications et Réseaux / Telecommunications and Networks Engineering)

---

## 📞 Support

For issues or questions:
1. Check the Data Explorer for data quality issues
2. Verify CSV format matches expected schema
3. Ensure all dependencies are installed correctly

---

## 🔮 Future Enhancements

Potential improvements:
- Integration with real network monitoring APIs
- Multi-user authentication and role-based access
- Historical trend analysis and predictive alerts
- Integration with SNMP for automated kill switch
- Database backend for persistent data storage
- REST API for external system integration
- Mobile app for field technicians




