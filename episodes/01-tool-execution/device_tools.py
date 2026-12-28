"""Read-only functions over fictional sample readings. No real equipment."""
from typing import Any

READINGS = {
    "PUMP-01": {"temperature_c": 58, "vibration_mm_s": 2.1},
    "PUMP-02": {"temperature_c": 81, "vibration_mm_s": 3.7},
    "PUMP-03": {"temperature_c": 69, "vibration_mm_s": 2.5},
}

# Teaching example only; not a real equipment operating limit.
DEMO_TEMPERATURE_THRESHOLD_C = 75


def get_device_reading(device_id: str) -> dict[str, Any]:
    """Return a fresh dictionary so the sample data cannot be changed by callers."""
    if device_id not in READINGS:
        raise ValueError(f"Unknown device: {device_id}")
    return {"device_id": device_id, **READINGS[device_id]}


def list_temperature_alerts() -> list[dict[str, Any]]:
    """Apply an explicit rule, not a learned model."""
    return [
        get_device_reading(device_id)
        for device_id, reading in READINGS.items()
        if reading["temperature_c"] >= DEMO_TEMPERATURE_THRESHOLD_C
    ]
