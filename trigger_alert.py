#!/usr/bin/env python3
"""
Flood Alert Trigger Script
Run this on your system to send flood alerts to all connected devices.
"""

import requests
import json
import sys

# Server configuration
SERVER_IP = "127.0.0.1"  # Localhost since running on same system
SERVER_PORT = 8000
ALERT_URL = f"http://{SERVER_IP}:{SERVER_PORT}/alert"

def send_alert(message, district="Unknown", language="en"):
    """Send a flood alert to all connected devices."""
    payload = {
        "message": message,
        "district": district,
        "language": language
    }

    try:
        response = requests.post(ALERT_URL, json=payload, timeout=5)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Alert sent successfully!")
            print(f"📡 Broadcast to: {result['details']['district']}")
            print(f"💬 Message: {result['details']['message']}")
            return True
        else:
            print(f"❌ Failed to send alert: HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        print("💡 Make sure the server is running: uvicorn alert_server:app --host 0.0.0.0 --port 8000")
        return False

def stop_alarm():
    """Stop any currently playing alarm."""
    try:
        response = requests.post(f"http://{SERVER_IP}:{SERVER_PORT}/stop-alarm", timeout=5)
        if response.status_code == 200:
            print("🔇 Alarm stop requested")
            return True
        else:
            print(f"❌ Failed to stop alarm: HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python trigger_alert.py \"Your alert message\" [district] [language]")
        print("  python trigger_alert.py --stop")
        print()
        print("Examples:")
        print("  python trigger_alert.py \"Flood warning in Tiruppur!\" \"Tiruppur\" \"ta\"")
        print("  python trigger_alert.py \"Emergency evacuation required!\"")
        print("  python trigger_alert.py --stop")
        return

    if sys.argv[1] == "--stop":
        stop_alarm()
        return

    message = sys.argv[1]
    district = sys.argv[2] if len(sys.argv) > 2 else "Unknown"
    language = sys.argv[3] if len(sys.argv) > 3 else "en"

    print(f"🚨 Sending flood alert...")
    send_alert(message, district, language)

if __name__ == "__main__":
    main()
