from __future__ import annotations

import os
from pathlib import Path


def list_circuitpython_drives() -> list[dict[str, str]]:
    roots: list[Path] = []
    user = os.environ.get("USER")
    parents = [Path("/mnt")]
    if user:
        parents.extend([Path("/media") / user, Path("/run/media") / user])

    for parent in parents:
        if parent.exists():
            roots.extend(path for path in parent.iterdir() if path.is_dir())

    return _circuitpy_roots(roots)


def _circuitpy_roots(paths: list[Path]) -> list[dict[str, str]]:
    return [{"root": str(path), "label": path.name} for path in paths if path.name.upper() == "CIRCUITPY"]
