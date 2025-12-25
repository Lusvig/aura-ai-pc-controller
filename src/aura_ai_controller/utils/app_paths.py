from __future__ import annotations

import os
import platform
from pathlib import Path


def get_app_data_dir(app_name: str = "aura-ai-controller") -> Path:
    system = platform.system().lower()

    if system == "windows":
        base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        return Path(base) / app_name

    if system == "darwin":
        return Path.home() / "Library" / "Application Support" / app_name

    xdg = os.environ.get("XDG_STATE_HOME")
    if xdg:
        return Path(xdg) / app_name

    return Path.home() / ".local" / "state" / app_name
