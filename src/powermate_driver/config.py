"""Configuration: defaults + optional JSON file.

Config file location:
  Windows: %APPDATA%\\powermate\\config.json
  macOS:   ~/Library/Application Support/powermate/config.json
  Linux:   ~/.config/powermate/config.json
"""
import json
import os
import sys

ACTIONS = ["volume_up", "volume_down", "mute", "play_pause",
           "next", "previous", "stop", "none"]

DEFAULTS = {
    "actions": {
        "rotate_right": "volume_up",
        "rotate_left": "volume_down",
        "click": "mute",
        "double_click": "next",
        "hold": "play_pause",
    },
    "steps_per_tick": 1,
    "double_click_time": 0.30,
    "hold_time": 0.60,
}


def config_path():
    if sys.platform == "win32":
        base = os.environ.get("APPDATA", os.path.expanduser("~"))
    elif sys.platform == "darwin":
        base = os.path.expanduser("~/Library/Application Support")
    else:
        base = os.environ.get("XDG_CONFIG_HOME", os.path.expanduser("~/.config"))
    return os.path.join(base, "powermate", "config.json")


def load():
    cfg = json.loads(json.dumps(DEFAULTS))
    path = config_path()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            user = json.load(f)
        cfg["actions"].update(user.get("actions", {}))
        for k in ("steps_per_tick", "double_click_time", "hold_time"):
            if k in user:
                cfg[k] = user[k]
    for gesture, action in cfg["actions"].items():
        if action not in ACTIONS:
            raise ValueError(f"Unknown action '{action}' for '{gesture}'. Valid: {ACTIONS}")
    return cfg


def write_default():
    path = config_path()
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(DEFAULTS, f, indent=2)
    return path
