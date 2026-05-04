from __future__ import annotations

import sys
from collections.abc import Callable

from circuitpython_mcp.platforms import linux, macos, windows

DriveLister = Callable[[], list[dict[str, str]]]


def get_drive_lister(platform: str | None = None) -> DriveLister:
    platform_name = platform or sys.platform
    if platform_name == "win32":
        return windows.list_circuitpython_drives
    if platform_name == "darwin":
        return macos.list_circuitpython_drives
    if platform_name.startswith("linux"):
        return linux.list_circuitpython_drives
    return linux.list_circuitpython_drives
