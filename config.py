"""Loads settings from config.json."""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")


def full_path(folder):
    """Relative folders are read from the project directory."""
    return os.path.normpath(os.path.join(BASE_DIR, os.path.expanduser(folder)))


def load_config():
    try:
        with open(CONFIG_FILE, encoding="utf-8") as f:
            settings = json.load(f)
        settings["folders"] = [full_path(p) for p in settings["folders"]]
        if settings.get("backup_folder"):
            settings["backup_folder"] = full_path(settings["backup_folder"])
        return settings
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f"Problem with config.json: {error!r}")