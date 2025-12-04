# alert_client.py
import socket, json
from plyer import notification

# Optional import for pygame
try:
    import pygame
    PYGAME_AVAILABLE = True
    pygame.mixer.init()  # Initialize mixer once
except ImportError:
    PYGAME_AVAILABLE = False
    print("⚠️ pygame not available - audio alerts disabled")

PORT = 37020

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("", PORT))

print("📡 Listening for flood alerts on LAN...")
print("Waiting for broadcast from Alert Server...\n")

while True:
    data, addr = sock.recvfrom(1024)
    try:
        alert = json.loads(data.decode('utf-8'))
        message = alert.get("message", "🚨 Flood Alert!")
        district = alert.get("district", "Unknown")
        print(f"\n🚨 ALERT RECEIVED from {addr[0]}")
        print(f"District: {district}")
        print(f"Message: {message}")
        print(f"Time: {alert.get('time')}\n")

        # Play alarm sound
        if PYGAME_AVAILABLE:
            try:
                pygame.mixer.music.load("alarm.mp3")
                pygame.mixer.music.play()
            except Exception as e:
                print("⚠️ Could not play alarm:", e)
        else:
            print("🔇 Audio alert skipped - pygame not available")

        # Show desktop popup
        notification.notify(
            title=f"🚨 Flood Alert - {district}",
            message=message,
            timeout=15
        )
    except Exception as e:
        print("⚠️ Error processing alert:", e)
