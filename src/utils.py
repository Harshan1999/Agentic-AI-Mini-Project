import json
import requests
from typing import Dict, Any, Optional
from pathlib import Path
import os

from .config import OPENWEATHER_API_KEY, OPENWEATHER_URL, OPENAI_API_KEY

SAMPLE_PATH = Path(__file__).resolve().parent.parent / "samples" / "sample_weather_nyc.json"

def fetch_weather_openweather(city: str) -> Dict[str, Any]:
    """Fetch current weather using OpenWeatherMap. If no API key, use sample data."""
    if not OPENWEATHER_API_KEY:
        print("[utils] OPENWEATHER_API_KEY not found — using sample data.")
        return load_sample_weather()
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}
    try:
        resp = requests.get(OPENWEATHER_URL, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"[utils] Error fetching weather: {e}. Falling back to sample.")
        return load_sample_weather()

def load_sample_weather() -> Dict[str, Any]:
    if SAMPLE_PATH.exists():
        with open(SAMPLE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"error": "sample not found"}

def simple_rule_summary(weather_data: Dict[str, Any]) -> str:
    """Create a short summary from OpenWeather-like JSON using simple rules."""
    if not weather_data or "weather" not in weather_data:
        return "No weather data available."

    try:
        main = weather_data.get("main", {})
        weather_desc = weather_data.get("weather", [{}])[0].get("description", "unknown")
        temp = main.get("temp")
        feels_like = main.get("feels_like")
        humidity = main.get("humidity")
        wind = weather_data.get("wind", {}).get("speed")
        city = weather_data.get("name", "the location")

        parts = [f"{city}: {weather_desc.capitalize()}."]
        if temp is not None:
            parts.append(f"Temp {temp}°C")
        if feels_like is not None:
            parts.append(f"(feels like {feels_like}°C)")
        if humidity is not None:
            parts.append(f"Humidity {humidity}%")
        if wind is not None:
            parts.append(f"Wind {wind} m/s")
        return " ".join(parts)
    except Exception as e:
        return f"Error summarizing weather: {e}"

def openai_summarize_weather(weather_text: str) -> Optional[str]:
    """If OPENAI_API_KEY is set, call OpenAI to summarize. Returns None if not available."""
    if not OPENAI_API_KEY:
        return None
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        prompt = (
            "Summarize the following weather data in 1-2 short sentences for a user:\n\n"
            f"{weather_text}\n\nSummary:"
        )
        resp = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=60,
            temperature=0.3,
        )
        return resp.choices[0].text.strip()
    except Exception as e:
        print(f"[utils] OpenAI summarization failed: {e}")
        return None
