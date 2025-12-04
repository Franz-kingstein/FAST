#!/usr/bin/env python3
"""
MCP Server for Flood Alert System
Allows external systems (like n8n) to trigger flood alerts
"""

import asyncio
import json
from typing import Any
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel
)
import requests

# Configuration
ALERT_SERVER_URL = "http://127.0.0.1:8000"

# Create MCP server instance
server = Server("flood-alert-system")

@server.list_resources()
async def handle_list_resources() -> list[Resource]:
    """List available resources."""
    return [
        Resource(
            uri="flood://alert/status",
            name="Alert System Status",
            description="Get the current status of the flood alert system",
            mimeType="application/json",
        ),
        Resource(
            uri="flood://alert/help",
            name="Alert System Help",
            description="Get help on how to use the flood alert system",
            mimeType="text/plain",
        )
    ]

@server.read_resource()
async def handle_read_resource(uri: str) -> str:
    """Read a specific resource."""
    if uri == "flood://alert/status":
        try:
            response = requests.get(f"{ALERT_SERVER_URL}/", timeout=5)
            if response.status_code == 200:
                return json.dumps({
                    "status": "operational",
                    "message": "Flood alert system is running",
                    "server_url": ALERT_SERVER_URL
                })
            else:
                return json.dumps({
                    "status": "error",
                    "message": "Alert server is not responding"
                })
        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": f"Cannot connect to alert server: {str(e)}"
            })
    
    elif uri == "flood://alert/help":
        return """
Flood Alert System - MCP Server Help
=====================================

Available Tools:
1. send_flood_alert - Send a flood alert to all connected devices
2. stop_flood_alarm - Stop any currently playing alarms
3. test_alert_system - Send a test alert to verify system is working

Usage Examples:
- Send alert: use send_flood_alert with message, district, and language
- Stop alarm: use stop_flood_alarm
- Test system: use test_alert_system

Integration with n8n:
1. Use HTTP Request node to call this MCP server
2. Or use the MCP tool directly from n8n workflows
3. Alerts will be sent to all WiFi-connected devices automatically
"""
    
    return "Resource not found"

@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="send_flood_alert",
            description="Send a flood alert to all connected devices on the WiFi network. This will trigger alarms, vibrations, and notifications on all mobile devices and computers connected to the system.",
            inputSchema={
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "description": "The flood alert message to broadcast (can be in any language including Tamil)",
                    },
                    "district": {
                        "type": "string",
                        "description": "The district or area affected by the flood",
                        "default": "Unknown"
                    },
                    "language": {
                        "type": "string",
                        "description": "Language code (e.g., 'en' for English, 'ta' for Tamil)",
                        "default": "en"
                    },
                },
                "required": ["message"],
            },
        ),
        Tool(
            name="stop_flood_alarm",
            description="Stop all currently playing flood alarms on all connected devices",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="test_alert_system",
            description="Send a test alert to verify the flood alert system is working correctly",
            inputSchema={
                "type": "object",
                "properties": {
                    "test_message": {
                        "type": "string",
                        "description": "Optional custom test message",
                        "default": "🧪 TEST ALERT: This is a test of the flood alert system"
                    }
                },
            },
        ),
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: dict | None) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Handle tool execution."""
    
    if name == "send_flood_alert":
        try:
            message = arguments.get("message", "")
            district = arguments.get("district", "Unknown")
            language = arguments.get("language", "en")
            
            if not message:
                return [TextContent(
                    type="text",
                    text="Error: Message is required"
                )]
            
            # Send alert to the FastAPI server
            payload = {
                "message": message,
                "district": district,
                "language": language
            }
            
            response = requests.post(
                f"{ALERT_SERVER_URL}/alert",
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                return [TextContent(
                    type="text",
                    text=f"✅ Flood alert sent successfully!\n\n"
                         f"District: {result['details']['district']}\n"
                         f"Message: {result['details']['message']}\n"
                         f"Time: {result['details']['time']}\n"
                         f"Language: {result['details']['language']}\n\n"
                         f"Alert has been broadcasted to all connected devices via:\n"
                         f"- WebSocket (real-time)\n"
                         f"- UDP broadcast\n"
                         f"- Mobile push notifications\n"
                         f"- Audio alarms\n"
                         f"- Device vibrations"
                )]
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Error sending alert: HTTP {response.status_code}"
                )]
                
        except requests.exceptions.ConnectionError:
            return [TextContent(
                type="text",
                text="❌ Error: Cannot connect to flood alert server.\n"
                     "Please ensure the server is running:\n"
                     "uvicorn alert_server:app --host 0.0.0.0 --port 8000"
            )]
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"❌ Error: {str(e)}"
            )]
    
    elif name == "stop_flood_alarm":
        try:
            response = requests.post(
                f"{ALERT_SERVER_URL}/stop-alarm",
                timeout=5
            )
            
            if response.status_code == 200:
                return [TextContent(
                    type="text",
                    text="🔇 Flood alarm stopped on all devices"
                )]
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Error stopping alarm: HTTP {response.status_code}"
                )]
                
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"❌ Error: {str(e)}"
            )]
    
    elif name == "test_alert_system":
        try:
            test_message = arguments.get("test_message", 
                "🧪 TEST ALERT: This is a test of the flood alert system")
            
            payload = {
                "message": test_message,
                "district": "Test District",
                "language": "en"
            }
            
            response = requests.post(
                f"{ALERT_SERVER_URL}/alert",
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                return [TextContent(
                    type="text",
                    text="✅ Test alert sent successfully!\n\n"
                         "All connected devices should have received:\n"
                         "- Push notification\n"
                         "- Audio alarm\n"
                         "- Vibration alert\n"
                         "- Screen flash\n\n"
                         "If you received these alerts, the system is working correctly!"
                )]
            else:
                return [TextContent(
                    type="text",
                    text=f"❌ Test failed: HTTP {response.status_code}"
                )]
                
        except Exception as e:
            return [TextContent(
                type="text",
                text=f"❌ Test failed: {str(e)}"
            )]
    
    else:
        return [TextContent(
            type="text",
            text=f"Unknown tool: {name}"
        )]

async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="flood-alert-system",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())
