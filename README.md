# Sentry Home IoT Controller
**Enterprise-Grade Automation for Everyone**



## Overview
Sentry Home IoT Controller is a robust, modular system designed to run on a Raspberry Pi. It provides real-time control over physical hardware (lights, fans, sensors) using the industrial-standard MQTT protocol.

## Installation Instructions (Step-by-Step)

### 1. Prerequisites
You will need a Raspberry Pi (3, 4, or 5) with Raspberry Pi OS installed.

### 2. Automatic Setup
1. Open the Terminal on your Raspberry Pi.
2. Run the following commands to install the necessary system components:
   ```bash
   sudo apt-get update
   sudo apt-get install -y mosquitto mosquitto-clients python3-pip
   sudo systemctl enable mosquitto
   sudo systemctl start mosquitto

3. Install Sentry Software
 * Navigate to the folder where you downloaded this script.
 * Install the Python dependencies:
   pip3 install -r requirements.txt

4. Running the Controller
Open two terminal windows:
 * Terminal 1 (The Brain):
   python3 main.py

 * Terminal 2 (The Dashboard):
   cd web && python3 app.py

5. Accessing the Dashboard
On any computer or phone connected to the same Wi-Fi, open a web browser and type:
http://your-raspberry-pi-ip:5000
Hardware Wiring
| Device | GPIO Pin | Type |
|---|---|---|
| Relay 1 (Light) | 17 | Output |
| Relay 2 (Fan) | 27 | Output |
| Motion Sensor | 22 | Input |
Customization
Edit config/settings.yaml to add more devices or change MQTT settings without touching the core code.
© 2026 Cyber Sentry Solutions. For support, visit cybersentrysolutions.com.
