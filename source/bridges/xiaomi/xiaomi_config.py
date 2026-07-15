#!/usr/bin/env python3
"""Shared per-user configuration for the Xiaomi remote bridge."""

from __future__ import annotations

import copy
import json
import os
from pathlib import Path


APPDATA = Path(os.environ.get("APPDATA", str(Path.home()))) / "RemoteBridgeHub"
CONFIG_PATH = APPDATA / "xiaomi.json"
KEYS_CONFIG_PATH = APPDATA / "xiaomi_keys.json"

APP_VERSION = "0.6.0"
MAPPING_SCHEMA_VERSION = 1

DEFAULT_ADDRESS = ""


def normalize_bluetooth_address(address: str) -> str:
    """Return a canonical Bluetooth MAC address without accepting placeholders."""

    compact = "".join(character for character in str(address) if character.isalnum())
    if len(compact) != 12 or any(
        character.lower() not in "0123456789abcdef" for character in compact
    ):
        raise ValueError("蓝牙地址应为 12 位十六进制，例如 AA:BB:CC:DD:EE:FF")
    compact = compact.upper()
    return ":".join(compact[index : index + 2] for index in range(0, 12, 2))


def bluetooth_device_token(address: str) -> str:
    """Return the Raw Input device-name token derived from a Bluetooth address."""

    try:
        return normalize_bluetooth_address(address).replace(":", "").lower()
    except ValueError:
        return ""


BUTTONS = (
    ("power", "电源键"),
    ("mic", "麦克风键"),
    ("up", "上键"),
    ("left", "左键"),
    ("ok", "确定键"),
    ("right", "右键"),
    ("down", "下键"),
    ("back", "返回键"),
    ("volume_up", "音量 +"),
    ("home", "主页键"),
    ("volume_down", "音量 -"),
    ("menu", "菜单键"),
    ("tv", "TV 键"),
)

BUTTON_ALIASES = {
    "up": ["kbd:VK_26:SC_048:E0:down", "kbd:VK_26:SC_048:N:down"],
    "down": ["kbd:VK_28:SC_050:E0:down", "kbd:VK_28:SC_050:N:down"],
    "left": ["kbd:VK_25:SC_04B:E0:down", "kbd:VK_25:SC_04B:N:down"],
    "right": ["kbd:VK_27:SC_04D:E0:down", "kbd:VK_27:SC_04D:N:down"],
    "ok": ["kbd:VK_0D:SC_01C:N:down"],
    "back": ["kbd:VK_A6:SC_000:E0:down", "kbd:VK_08:SC_00E:N:down"],
    "home": ["kbd:VK_AC:SC_000:E0:down", "kbd:VK_24:SC_047:E0:down"],
    "menu": ["kbd:VK_5D:SC_05D:E0:down"],
    "tv": ["kbd:VK_C0:SC_029:N:down"],
    "power": ["kbd:VK_FF:SC_05E:E0:down"],
    "volume_up": ["kbd:VK_AF:SC_000:E0:down"],
    "volume_down": ["kbd:VK_AE:SC_000:E0:down"],
    "mic": [],
}


DEFAULT_BUTTON_BINDINGS = {
    "power": [{"type": "hotkey", "keys": ["esc"]}],
    "mic": [{"type": "hotkey", "keys": ["leftalt", "-"]}],
    "up": [{"type": "hotkey", "keys": ["up"]}],
    "left": [{"type": "hotkey", "keys": ["left"]}],
    "ok": [{"type": "hotkey", "keys": ["enter"]}],
    "right": [{"type": "hotkey", "keys": ["right"]}],
    "down": [{"type": "hotkey", "keys": ["down"]}],
    "back": [{"type": "hotkey", "keys": ["backspace"]}],
    "volume_up": [{"type": "hotkey", "keys": ["volume_up"]}],
    "home": [{"type": "hotkey", "keys": ["leftwin", "d"]}],
    "volume_down": [{"type": "hotkey", "keys": ["volume_down"]}],
    "menu": [{"type": "hotkey", "keys": ["shift", "f10"]}],
    "tv": [{"type": "hotkey", "keys": ["alt", "esc"]}],
}


def default_config() -> dict:
    return {
        "version": APP_VERSION,
        "address": DEFAULT_ADDRESS,
        "gain_db": 10.0,
        "retry_delay": 3.0,
        "voice_shortcut_enabled": True,
        "voice_hotkey": "LeftAlt+-",
        "voice_trigger_mode": "hold",
        "raw_mapping_enabled": True,
        "tv_action_ready_delay": 2.0,
        "special_key_hook_enabled": True,
        "hid_report_tap_enabled": True,
        "back_repeat_delay": 0.45,
        "back_repeat_interval": 0.10,
        "volume_repeat_delay": 0.40,
        "volume_repeat_interval": 0.12,
    }


def default_keys_config(address: str = DEFAULT_ADDRESS) -> dict:
    device_token = bluetooth_device_token(address)
    return {
        "profile_name": "Xiaomi remote isolated mapping",
        "mapping_schema_version": MAPPING_SCHEMA_VERSION,
        "device_match": [device_token] if device_token else [],
        "allow_all_devices_for_actions": False,
        "listen_keyboard": True,
        "listen_mouse": False,
        "listen_consumer": True,
        "dedupe_hid_reports": True,
        "learn_log": "xiaomi-keys/learn_events.jsonl",
        "action_log": "xiaomi-keys/action_events.jsonl",
        "handle_key_up": False,
        "handle_mouse_move": False,
        "button_aliases": copy.deepcopy(BUTTON_ALIASES),
        "button_bindings": copy.deepcopy(DEFAULT_BUTTON_BINDINGS),
        "bindings": {},
    }


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def load_config(path: Path = CONFIG_PATH) -> dict:
    defaults = default_config()
    config = defaults.copy()
    if path.exists():
        loaded = _read_json(path)
        if isinstance(loaded, dict):
            config.update(loaded)
    config = {key: config.get(key, value) for key, value in defaults.items()}
    config["version"] = APP_VERSION
    save_config(config, path)
    return config


def save_config(config: dict, path: Path = CONFIG_PATH) -> None:
    _write_json(path, config)


def load_keys_config(
    path: Path = KEYS_CONFIG_PATH, address: str = DEFAULT_ADDRESS
) -> dict:
    device_token = bluetooth_device_token(address)
    config = default_keys_config(address)
    loaded_schema = MAPPING_SCHEMA_VERSION
    if path.exists():
        loaded = _read_json(path)
        if isinstance(loaded, dict):
            loaded_schema = int(loaded.get("mapping_schema_version", 0) or 0)
            config.update(loaded)
    config["device_match"] = [device_token] if device_token else []
    config["allow_all_devices_for_actions"] = False
    config["listen_keyboard"] = True
    config["listen_mouse"] = False
    aliases = config.setdefault("button_aliases", {})
    for key, values in BUTTON_ALIASES.items():
        aliases.setdefault(key, copy.deepcopy(values))
    bindings = config.setdefault("button_bindings", {})
    if loaded_schema < MAPPING_SCHEMA_VERSION:
        for button_id, actions in DEFAULT_BUTTON_BINDINGS.items():
            bindings.setdefault(button_id, copy.deepcopy(actions))
    config["mapping_schema_version"] = MAPPING_SCHEMA_VERSION
    config.setdefault("bindings", {})
    save_keys_config(config, path)
    return config


def save_keys_config(config: dict, path: Path = KEYS_CONFIG_PATH) -> None:
    _write_json(path, config)
