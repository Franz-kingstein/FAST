# alert_server.py
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import socket, json, asyncio, datetime
from fastapi import WebSocket
from typing import List

# Optional import for pygame
try:
    import pygame
    PYGAME_AVAILABLE = True
    pygame.mixer.init()  # Initialize mixer once
except ImportError:
    PYGAME_AVAILABLE = False
    print("⚠️ pygame not available - audio alerts disabled")

app = FastAPI(title="Local Flood Alert Server")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# WebSocket connections for real-time alerts
active_connections: List[WebSocket] = []

# Define alert data model
class AlertPayload(BaseModel):
    message: str
    district: str | None = "Unknown"
    language: str | None = "en"

# UDP broadcast function
def broadcast_alert(message: dict):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    data = json.dumps(message).encode('utf-8')
    sock.sendto(data, ('<broadcast>', 37020))
    sock.close()
    print("📡 Alert broadcasted to all devices.")

# Play local alarm on the server
def play_alarm():
    if not PYGAME_AVAILABLE:
        print("🔇 Audio alert skipped - pygame not available")
        return
    
    try:
        pygame.mixer.music.load("alarm.mp3")
        pygame.mixer.music.play()
    except Exception as e:
        print("⚠️ Could not play alarm:", e)

# Stop the alarm
def stop_alarm():
    if not PYGAME_AVAILABLE:
        return
    
    try:
        pygame.mixer.music.stop()
        print("🔇 Alarm stopped")
    except Exception as e:
        print("⚠️ Could not stop alarm:", e)

# WebSocket endpoint for real-time alerts
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    try:
        while True:
            # Keep connection alive
            await websocket.receive_text()
    except:
        active_connections.remove(websocket)

# Broadcast to all WebSocket connections
async def broadcast_websocket(message: dict):
    for connection in active_connections[:]:  # Copy list to avoid modification during iteration
        try:
            await connection.send_json(message)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    # Send to service worker for push notifications
            await connection.send_json({
                "type": "alert",
                "district": message.get("district", "Unknown"),
                "message": message.get("message", ""),
                "time": message.get("time", "")
            })
        except:
            active_connections.remove(connection)

# Stop alarm endpoint
@app.post("/stop-alarm")
async def stop_alarm_endpoint():
    print("\n🔇 STOP ALARM requested")
    
    # Stop local alarm on server
    loop = asyncio.get_event_loop()
    loop.run_in_executor(None, stop_alarm)
    
    # Broadcast stop command to all connected devices via WebSocket
    stop_message = {
        "type": "stop_alarm",
        "action": "stop",
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    await broadcast_websocket(stop_message)
    print("📡 Stop command broadcasted to all connected devices\n")
    
    return {"status": "success", "message": "Alarm stopped on all devices"}

# Web interface for devices connected to WiFi
@app.get("/", response_class=HTMLResponse)
async def get_web_interface():
    try:
        with open("static/index.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return """
        <h1>🚨 Flood Alert System</h1>
        <p>Web interface file not found. Please ensure static/index.html exists.</p>
        <p>You can still use the API endpoints directly.</p>
        """

@app.post("/alert")
async def alert(payload: AlertPayload):
    msg = {
        "message": payload.message,
        "district": payload.district,
        "language": payload.language,
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    print(f"\n🚨 ALERT TRIGGERED for {msg['district']} at {msg['time']}")
    print(f"Message: {msg['message']}\n")

    # Parallel actions
    loop = asyncio.get_event_loop()
    loop.run_in_executor(None, play_alarm)
    loop.run_in_executor(None, broadcast_alert, msg)
    
    # Broadcast via WebSocket to all connected devices
    await broadcast_websocket(msg)

    return {"status": "Broadcast sent", "details": msg}

# Ensure the app is available at module level
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
