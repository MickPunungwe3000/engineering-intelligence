"""Manually constructed requests stand in for future model tool calls."""
import json

from tool_executor import execute_tool

EXAMPLES = [
    {"tool": "get_device_reading", "arguments": {"device_id": "PUMP-02"}},
    {"tool": "list_temperature_alerts", "arguments": {}},
    {"tool": "restart_device", "arguments": {"device_id": "PUMP-02"}},
    {"tool": "get_device_reading", "arguments": {"device_id": 2}},
]

if __name__ == "__main__":
    for request in EXAMPLES:
        print(f"Request: {json.dumps(request)}")
        print(f"Response: {json.dumps(execute_tool(request), indent=2)}\n")
