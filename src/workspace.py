# Tor Browser Launcher (v1.8.8) — Portable Workspace Helper (build 159ee856)
import json
import os
import platform

APP_METADATA = {
    "name": "Tor Browser Launcher",
    "version": "v1.8.8",
    "build_id": "159ee856",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
