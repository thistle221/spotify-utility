# Spotify (v2.9.3) — Portable Workspace Helper (build 7c81e3d9)
import json
import os
import platform

APP_METADATA = {
    "name": "Spotify",
    "version": "v2.9.3",
    "build_id": "7c81e3d9",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
