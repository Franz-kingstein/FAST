#!/bin/bash
# Start Flood Alert System - All Components

echo "🚨 Starting Flood Alert System..."
echo "================================="

# Activate virtual environment
source venv/bin/activate

# Start the main alert server in background
echo "📡 Starting Alert Server..."
uvicorn alert_server:app --host 0.0.0.0 --port 8000 &
ALERT_PID=$!

sleep 3

# Display status
echo ""
echo "✅ Flood Alert System Started!"
echo "================================="
echo ""
echo "📊 System Status:"
echo "  - Alert Server: Running (PID: $ALERT_PID)"
echo "  - Server URL: http://$(hostname -I | awk '{print $1}'):8000"
echo ""
echo "📱 Mobile Setup:"
echo "  1. Connect to 'admin' WiFi"
echo "  2. Open: http://$(hostname -I | awk '{print $1}'):8000"
echo "  3. Tap 'Enable Alerts & Sound'"
echo "  4. Keep browser minimized"
echo ""
echo "🔧 For n8n Engineer:"
echo "  API Endpoint: POST http://$(hostname -I | awk '{print $1}'):8000/alert"
echo "  Documentation: See API_DOCUMENTATION.md"
echo "  Example workflow: See n8n_workflow_example.json"
echo ""
echo "⌨️  Commands:"
echo "  - Send alert: python3 trigger_alert.py \"Your message\" \"District\" \"language\""
echo "  - Stop alarm: python3 trigger_alert.py --stop"
echo ""
echo "🛑 To stop: Press Ctrl+C or run: pkill -f uvicorn"
echo ""

# Wait for Ctrl+C
trap "echo ''; echo '🛑 Stopping Flood Alert System...'; kill $ALERT_PID 2>/dev/null; echo '✅ Stopped'; exit 0" SIGINT SIGTERM

# Keep script running
wait
