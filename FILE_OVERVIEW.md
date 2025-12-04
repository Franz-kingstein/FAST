# Flood Alert System - File Overview

## 📁 Project Structure

```
/home/franz/Documents/Flood/
├── alert_server.py              # Main FastAPI server
├── alert_client.py              # UDP client (legacy)
├── trigger_alert.py             # Command-line trigger script
├── mcp_server.py                # MCP server for n8n integration
├── start_system.sh              # Start script for entire system
├── alarm.mp3                    # Alert sound file
├── venv/                        # Python virtual environment
├── static/                      # Web interface files
│   ├── index.html              # Main web interface
│   ├── sw.js                   # Service worker for push notifications
│   ├── manifest.json           # PWA manifest
│   ├── alarm.mp3               # Alert sound (copy)
│   └── alert-icon.png          # Notification icon
└── Documentation/
    ├── HANDOVER_N8N_ENGINEER.md    # Main integration guide
    ├── API_DOCUMENTATION.md        # Complete API reference
    ├── MCP_README.md              # MCP server documentation
    └── n8n_workflow_example.json  # Example n8n workflow
```

## 📄 File Descriptions

### Core System Files

**alert_server.py**
- Main FastAPI application server
- Handles HTTP API endpoints
- Manages WebSocket connections
- Broadcasts alerts via UDP
- Plays audio alarms
- Serves web interface

**alert_client.py**
- Legacy UDP client (optional)
- Listens for broadcast alerts
- Shows desktop notifications
- Plays audio on client machines

**trigger_alert.py**
- Command-line interface for triggering alerts
- Simple Python script
- Usage: `python3 trigger_alert.py "message" "district" "language"`
- Also: `python3 trigger_alert.py --stop`

**mcp_server.py**
- Model Context Protocol server
- Provides standardized interface for n8n
- Optional - can use direct HTTP API instead

### Web Interface Files

**static/index.html**
- Mobile-friendly web interface
- Real-time WebSocket connection
- Audio playback controls
- Notification management
- Service worker registration

**static/sw.js**
- Service worker for background notifications
- Handles push notifications when browser closed
- Manages notification display

**static/manifest.json**
- Progressive Web App manifest
- Enables "Add to Home Screen" feature
- App configuration

### Documentation Files

**HANDOVER_N8N_ENGINEER.md**
- **START HERE** - Main integration guide
- Quick start instructions
- API reference
- n8n workflow examples
- Troubleshooting guide

**API_DOCUMENTATION.md**
- Complete API endpoint documentation
- Request/response examples
- Error handling
- Testing procedures

**MCP_README.md**
- MCP server setup (if needed)
- MCP tool descriptions
- Alternative integration method

**n8n_workflow_example.json**
- Ready-to-import n8n workflow
- Example flood detection integration
- Can be customized for your needs

### Utility Files

**start_system.sh**
- Bash script to start entire system
- Shows connection info
- Displays server IP
- Usage: `./start_system.sh`

**alarm.mp3**
- Default alert sound file
- Can be replaced with custom audio
- Copied to static/ directory for web access

## 🚀 Quick Reference

### For n8n Engineer

**Essential Files:**
1. `HANDOVER_N8N_ENGINEER.md` - Read this first
2. `API_DOCUMENTATION.md` - API details
3. `n8n_workflow_example.json` - Import into n8n

**Integration Method:**
- Simple HTTP POST to `/alert` endpoint
- No MCP needed unless you want it

**Server URL:**
```
http://YOUR_SERVER_IP:8000/alert
```

### For System Administrator

**To Start System:**
```bash
./start_system.sh
```

**To Trigger Alert:**
```bash
python3 trigger_alert.py "Message" "District" "Language"
```

**To Stop Alarm:**
```bash
python3 trigger_alert.py --stop
```

### For End Users (Mobile)

**Setup:**
1. Open: `http://SERVER_IP:8000`
2. Tap "Enable Alerts & Sound"
3. Keep browser minimized

**Files They Interact With:**
- `static/index.html` (web interface)
- `static/alarm.mp3` (sound)

## 📊 System Components

```
┌─────────────────────────────────────────────────────┐
│  n8n Engineer Uses:                                 │
│  - HTTP API (alert_server.py endpoints)            │
│  - Documentation (HANDOVER_N8N_ENGINEER.md)        │
│  - Example workflow (n8n_workflow_example.json)    │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│  System Admin Uses:                                 │
│  - start_system.sh (start server)                  │
│  - trigger_alert.py (manual alerts)                │
│  - alert_server.py (main server)                   │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│  End Users Access:                                  │
│  - static/index.html (web interface)               │
│  - Notifications & alarms                          │
└─────────────────────────────────────────────────────┘
```

## 🔧 Dependencies

**Python Packages (in venv):**
- fastapi - Web framework
- uvicorn - ASGI server
- websockets - WebSocket support
- pygame - Audio playback
- requests - HTTP client
- pydantic - Data validation
- mcp - Model Context Protocol (optional)

**System Requirements:**
- Python 3.12+
- Linux (Ubuntu/Debian)
- WiFi network
- Port 8000 available

## 📝 Configuration

**Server IP:**
- Get with: `hostname -I | awk '{print $1}'`
- Update in documentation if changed

**Port:**
- Default: 8000
- Change in: `alert_server.py` and `mcp_server.py`

**Audio File:**
- Location: `alarm.mp3` and `static/alarm.mp3`
- Format: MP3
- Replace with custom audio if needed

## 🎯 Integration Priority

**For n8n Engineer (Priority Order):**

1. **Read First:**
   - `HANDOVER_N8N_ENGINEER.md`

2. **Test With:**
   - curl commands from `API_DOCUMENTATION.md`

3. **Implement:**
   - HTTP Request node in n8n
   - POST to `/alert` endpoint

4. **Reference:**
   - `n8n_workflow_example.json`
   - `API_DOCUMENTATION.md`

**Don't Need (Unless Specified):**
- `mcp_server.py` - Only if using MCP protocol
- `alert_client.py` - Legacy, for desktop notifications
- `start_system.sh` - Admin uses this

## 📞 Support

**Questions About:**
- API Integration → See `API_DOCUMENTATION.md`
- n8n Workflows → See `HANDOVER_N8N_ENGINEER.md`
- MCP Protocol → See `MCP_README.md`
- System Setup → See `start_system.sh` and comments

**System Administrator Contact:**
- Server location: `/home/franz/Documents/Flood`
- WiFi network: admin
- Server IP: Get with `hostname -I`

---

**Last Updated:** October 7, 2025  
**Version:** 1.0.0
