"""
Sentry Home IoT Controller 
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2026-01-01
Description: Web-based control interface for the Sentry system.
"""

from flask import Flask, render_template, request, jsonify
import paho.mqtt.publish as publish
import yaml

app = Flask(__name__)

with open('../config/settings.yaml', 'r') as f:
    config = yaml.safe_load(f)

@app.route('/')
def index():
    return """
    <html>
        <head><title>Sentry IoT Dashboard</title></head>
        <body style='font-family: sans-serif; text-align: center; padding: 50px;'>
            <h1>Sentry Home IoT Controller</h1>
            <div style='margin: 20px;'>
                <button onclick="control(17, 'ON')">Light ON</button>
                <button onclick="control(17, 'OFF')">Light OFF</button>
            </div>
            <script>
                function control(id, action) {
                    fetch('/control', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({device_id: id, action: action})
                    });
                }
            </script>
        </body>
    </html>
    """

@app.route('/control', methods=['POST'])
def control():
    data = request.json
    publish.single(
        config['mqtt']['topics']['commands'],
        payload=json.dumps(data),
        hostname=config['mqtt']['broker']
    )
    return jsonify({"status": "success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
