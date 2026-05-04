from __future__ import annotations

from pathlib import Path


def list_circuitpython_drives() -> list[dict[str, str]]:
    volumes = Path("/Volumes")
    if not volumes.exists():
        return []

    return [
        {"root": str(path), "label": path.name}
        for path in volumes.iterdir()
        if path.is_dir() and path.name.upper() == "CIRCUITPY"
    ]
