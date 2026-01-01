"""
Sentry Home IoT Controller 
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2026-01-01
Description: Main logic for handling MQTT communication and GPIO hardware control.
"""

import sys
import time
import json
import yaml
import logging
import paho.mqtt.client as mqtt
import RPi.GPIO as GPIO

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - Sentry - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler("logs/sentry_iot.log"), logging.StreamHandler()]
)

class SentryController:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        self.setup_gpio()
        self.client = mqtt.Client(client_id=self.config['mqtt']['client_id'])
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

    def setup_gpio(self):
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        
        # Setup Relays
        for relay in self.config['hardware']['relays']:
            GPIO.setup(relay['pin'], GPIO.OUT)
            GPIO.output(relay['pin'], GPIO.LOW if relay['initial'] == "OFF" else GPIO.HIGH)
            logging.info(f"Initialized {relay['name']} on Pin {relay['pin']}")

        # Setup Sensors
        for sensor in self.config['hardware']['sensors']:
            GPIO.setup(sensor['pin'], GPIO.IN)
            logging.info(f"Initialized {sensor['name']} on Pin {sensor['pin']}")

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logging.info("Connected to Sentry MQTT Broker")
            client.subscribe(self.config['mqtt']['topics']['commands'])
        else:
            logging.error(f"Connection failed with code {rc}")

    def on_message(self, client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode())
            device_id = payload.get('device_id')
            action = payload.get('action') # ON/OFF
            
            for relay in self.config['hardware']['relays']:
                if relay['pin'] == device_id:
                    state = GPIO.HIGH if action == "ON" else GPIO.LOW
                    GPIO.output(relay['pin'], state)
                    logging.info(f"Action: {action} on {relay['name']}")
                    self.publish_status(relay['name'], action)
                    
        except Exception as e:
            logging.error(f"Error processing message: {e}")

    def publish_status(self, device, state):
        status_msg = json.dumps({"device": device, "status": state, "timestamp": time.time()})
        self.client.publish(self.config['mqtt']['topics']['status'], status_msg)

    def run(self):
        try:
            self.client.connect(self.config['mqtt']['broker'], self.config['mqtt']['port'])
            self.client.loop_start()
            logging.info("Sentry Core is running...")
            
            while True:
                # Periodic Telemetry (Sensors)
                for sensor in self.config['hardware']['sensors']:
                    if sensor['type'] == "PIR":
                        motion = GPIO.input(sensor['pin'])
                        if motion:
                            self.publish_status(sensor['name'], "MOTION_DETECTED")
                time.sleep(1)
        except KeyboardInterrupt:
            logging.info("Shutting down Sentry...")
        finally:
            GPIO.cleanup()
            self.client.loop_stop()

if __name__ == "__main__":
    controller = SentryController("config/settings.yaml")
    controller.run()
