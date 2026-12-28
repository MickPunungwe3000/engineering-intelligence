"""A small allowlisted dispatcher for structured, read-only tool requests."""
from typing import Any

from device_tools import get_device_reading, list_temperature_alerts

# A tool name can map only to a known function and its expected arguments.
TOOLS = {
    "get_device_reading": (get_device_reading, {"device_id": str}),
    "list_temperature_alerts": (list_temperature_alerts, {}),
}


def execute_tool(request: dict[str, Any]) -> dict[str, Any]:
    """Validate a caller's request before executing a registered function."""
    if not isinstance(request, dict):
        return {"status": "error", "error": "Request must be an object"}
    if set(request) != {"tool", "arguments"}:
        return {"status": "error", "error": "Expected tool and arguments"}

    name = request["tool"]
    arguments = request["arguments"]

    if not isinstance(name, str) or name not in TOOLS:
        return {"status": "error", "error": "Unknown tool"}
    if not isinstance(arguments, dict):
        return {"status": "error", "error": "Arguments must be an object"}

    function, schema = TOOLS[name]
    if set(arguments) != set(schema):
        return {"status": "error", "error": "Invalid argument names"}
    for key, expected_type in schema.items():
        if not isinstance(arguments[key], expected_type):
            return {"status": "error", "error": f"Invalid type for {key}"}

    try:
        result = function(**arguments)
    except ValueError as exc:
        return {"status": "error", "error": str(exc)}

    return {"status": "success", "tool": name, "result": result}
