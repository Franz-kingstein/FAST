# Flood Alert System - MCP Server

## Overview
This MCP (Model Context Protocol) server provides an interface for n8n workflows to trigger flood alerts across all connected devices on your WiFi network.

## Features
- Send flood alerts to all connected devices
- Multi-language support (English, Tamil, etc.)
- Stop alarms remotely
- Test alert functionality
- Real-time notifications via WebSocket
- Audio alarms, vibrations, and visual alerts

## Installation

### Prerequisites
```bash
# Ensure Python 3.12+ is installed
python3 --version

# Navigate to the Flood directory
cd /home/franz/Documents/Flood

# Activate virtual environment
source venv/bin/activate

# Install dependencies (already done)
pip install mcp requests fastapi uvicorn websockets pygame
```

### Start the Alert Server
```bash
# Terminal 1: Start the FastAPI alert server
source venv/bin/activate
uvicorn alert_server:app --host 0.0.0.0 --port 8000
```

### Start the MCP Server
```bash
# Terminal 2: Start the MCP server
source venv/bin/activate
python3 mcp_server.py
```

## Usage with n8n

### Method 1: Direct HTTP Integration (Recommended for n8n)

The n8n engineer can use HTTP Request nodes directly:

#### Send Flood Alert
```javascript
// n8n HTTP Request Node Configuration
Method: POST
URL: http://YOUR_SERVER_IP:8000/alert
Headers: Content-Type: application/json
Body:
{
  "message": "⚠️ Flood warning! Evacuate immediately!",
  "district": "Tiruppur",
  "language": "en"
}
```

#### Stop Alarm
```javascript
Method: POST
URL: http://YOUR_SERVER_IP:8000/stop-alarm
```

### Method 2: MCP Integration

If n8n supports MCP protocol, configure:

```json
{
  "mcpServers": {
    "flood-alert": {
      "command": "python3",
      "args": ["/home/franz/Documents/Flood/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/home/franz/Documents/Flood/venv/lib/python3.12/site-packages"
      }
    }
  }
}
```

## API Endpoints

### 1. Send Flood Alert
**Endpoint:** `POST /alert`

**Request Body:**
```json
{
  "message": "Flood alert message (any language)",
  "district": "District name",
  "language": "en" // or "ta" for Tamil
}
```

**Response:**
```json
{
  "status": "Broadcast sent",
  "details": {
    "message": "Flood alert message",
    "district": "Tiruppur",
    "language": "ta",
    "time": "2025-10-07 23:00:00"
  }
}
```

### 2. Stop Alarm
**Endpoint:** `POST /stop-alarm`

**Response:**
```json
{
  "status": "Alarm stop requested"
}
```

### 3. Get Status
**Endpoint:** `GET /`

Returns the web interface (also confirms server is running)

## MCP Tools Available

### 1. send_flood_alert
Sends flood alert to all connected devices

**Parameters:**
- `message` (required): Alert message
- `district` (optional): Affected area
- `language` (optional): Language code (default: "en")

**Example:**
```python
send_flood_alert(
    message="வெள்ள எச்சரிக்கை! உடனே வெளியேறுங்கள்!",
    district="Tiruppur",
    language="ta"
)
```

### 2. stop_flood_alarm
Stops all currently playing alarms

**Parameters:** None

### 3. test_alert_system
Sends a test alert to verify system functionality

**Parameters:**
- `test_message` (optional): Custom test message

## n8n Workflow Example

```
[Trigger: Flood Detection] 
    ↓
[Function: Process Data]
    ↓
[HTTP Request: Send Alert]
    Method: POST
    URL: http://10.241.169.224:8000/alert
    Body: {
        "message": "{{$json.floodWarning}}",
        "district": "{{$json.district}}",
        "language": "ta"
    }
    ↓
[Notification: Log Success]
```

## Testing

### Test from Command Line
```bash
# Test with curl
curl -X POST http://127.0.0.1:8000/alert \
     -H "Content-Type: application/json" \
     -d '{
           "message": "Test flood alert from n8n integration",
           "district": "Test District",
           "language": "en"
         }'

# Test with Python script
python3 trigger_alert.py "Test message"

# Stop alarm
python3 trigger_alert.py --stop
```

### Test from n8n
1. Create HTTP Request node
2. Configure as shown above
3. Execute workflow
4. All connected mobile devices should receive alert

## Mobile Device Setup

Users must:
1. Connect to "admin" WiFi
2. Open browser: `http://YOUR_SERVER_IP:8000`
3. Tap "Enable Alerts & Sound" button
4. Grant notification permission
5. Keep browser minimized (don't close)

## What Happens When Alert is Triggered

On all connected devices:
- ✅ Push notification appears
- ✅ Alarm sound plays (looped)
- ✅ Phone vibrates in pattern
- ✅ Screen flashes red
- ✅ WebSocket real-time update

## Troubleshooting

### Server not responding
```bash
# Check if server is running
ps aux | grep uvicorn

# Restart server
pkill -f uvicorn
uvicorn alert_server:app --host 0.0.0.0 --port 8000
```

### No alarms on mobile
- Ensure browser tab is open (minimized, not closed)
- Check notification permissions
- Tap "Enable Alerts & Sound" button

### MCP server issues
```bash
# Test MCP server
python3 mcp_server.py

# Check logs
tail -f /var/log/flood-alert.log
```

## Configuration

### Change Alert Server Port
Edit `mcp_server.py`:
```python
ALERT_SERVER_URL = "http://127.0.0.1:8000"  # Change port here
```

### Change Alert Server IP (for n8n)
Use your server's IP address:
```
http://10.241.169.224:8000
```

## Security Notes

- System uses local WiFi network only
- No internet connection required
- No external APIs or services
- All data stays on local network

## Support

For issues or questions, check:
- Server logs: Terminal running uvicorn
- Browser console: Mobile device (F12 or inspect)
- Network connectivity: Ping server IP

## License

MIT License - Free to use and modify

---

## Quick Start for n8n Engineer

1. **Get Server IP:**
   ```bash
   hostname -I | awk '{print $1}'
   ```

2. **In n8n, create HTTP Request node:**
   - Method: POST
   - URL: `http://YOUR_IP:8000/alert`
   - Headers: `Content-Type: application/json`
   - Body: 
   ```json
   {
     "message": "Your flood warning message",
     "district": "District name",
     "language": "en"
   }
   ```

3. **Test it!** All devices on WiFi will receive alert immediately.

That's it! No complex setup needed. 🎉
