"""
Agent B: executes tasks. Each task is a dict with a 'type' and 'payload'.
Example task: {"type": "get_weather", "payload": {"city": "New York"}}
"""

from typing import Dict, Any
from .utils import fetch_weather_openweather

def execute_task(task: Dict[str, Any]) -> Dict[str, Any]:
    ttype = task.get("type")
    payload = task.get("payload", {})

    if ttype == "get_weather":
        city = payload.get("city") or payload.get("location") or "New York"
        weather = fetch_weather_openweather(city)
        return {"status": "ok", "task": task, "result": weather}
    else:
        return {"status": "error", "task": task, "error": f"Unknown task type: {ttype}"}
