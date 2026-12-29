"""Configuration loader for PySentinel."""

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")


def load_config():
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            config = json.load(file)

        return config

    except FileNotFoundError:
        raise SystemExit("config.json file not found.")

    except json.JSONDecodeError as error:
        raise SystemExit(f"Invalid config.json: {error}")