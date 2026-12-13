"""
J.A.R.V.I.S. OS — Universal Configuration Loader
System defaults live here. Buyer-specific details are loaded from user_config.json.
"""

import json
import os
import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USER_CONFIG_PATH = os.path.join(BASE_DIR, "user_config.json")

# ==========================================
# DEFAULT SYSTEM SETTINGS (SAFE FOR GITHUB)
# ==========================================
DEFAULT_USER_CONFIG = {
    "user_name": "Sir",
    "ollama_host": "http://localhost:11434",
    "ollama_model": "llama3.2:1b",
    "city": "New York, NY",
    "lat": 40.7128,
    "lon": -74.0060,
    "temp_unit": "fahrenheit",       # "fahrenheit" or "celsius"
    "icloud_ics_url": "",            # Optional public iCloud .ics link
    "airplay_name": "JARVIS Desk",
    "favorite_podcasts": [
        "Accidental Tech Podcast",
        "The Daily"
    ]
}

# ==========================================
# FIXED HARDWARE & HUD THEME CONSTANTS
# ==========================================
ASSISTANT_NAME = "J.A.R.V.I.S."
WAKE_WORDS = ["jarvis", "hey jarvis"]

SYSTEM_PROMPT = (
    "You are J.A.R.V.I.S., a concise, intelligent desk HUD assistant. "
    "Keep responses brief (1 to 2 short sentences) so they sound natural when spoken aloud."
)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480
FULLSCREEN = True
FPS = 30

# HUD Color Palette (RGB)
COLOR_BG = (8, 12, 20)
COLOR_PRIMARY = (0, 210, 255)
COLOR_SECONDARY = (0, 110, 150)
COLOR_TEXT = (230, 245, 255)
COLOR_ALERT = (255, 85, 85)


def geocode_city(city_name: str):
    """Automatically converts any buyer's city name into lat/lon using Open-Meteo (no API key needed)."""
    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"
        res = requests.get(
            url,
            params={
                "name": city_name,
                "count": 1,
                "language": "en",
                "format": "json",
            },
            timeout=5,
        )
        res.raise_for_status()
        data = res.json()
        if data.get("results"):
            top = data["results"][0]
            return top["latitude"], top["longitude"]
    except Exception:
        pass
    return DEFAULT_USER_CONFIG["lat"], DEFAULT_USER_CONFIG["lon"]


def load_config() -> dict:
    """Loads buyer settings from user_config.json, falling back to defaults."""
    config = DEFAULT_USER_CONFIG.copy()
    if os.path.exists(USER_CONFIG_PATH):
        try:
            with open(USER_CONFIG_PATH, "r", encoding="utf-8") as f:
                saved = json.load(f)
                config.update(saved)
        except Exception as e:
            print(f"[Config] Warning: Could not read user_config.json ({e}). Using defaults.")
    return config


def save_config(new_settings: dict):
    """Saves buyer settings to user_config.json."""
    config = load_config()
    config.update(new_settings)
    with open(USER_CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)


# Active configuration dictionary imported by all other JARVIS modules
SETTINGS = load_config()
