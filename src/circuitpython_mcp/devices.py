from __future__ import annotations

import ctypes
import os
import string
import sys
from pathlib import Path
from typing import Any

from serial.tools import list_ports


def list_circuitpython_drives() -> list[dict[str, str]]:
    if sys.platform == "win32":
        return _list_windows_circuitpy_drives()
    return _list_posix_circuitpy_drives()


def list_serial_ports() -> list[dict[str, Any]]:
    ports: list[dict[str, Any]] = []
    for port in list_ports.comports():
        ports.append(
            {
                "device": port.device,
                "name": port.name,
                "description": port.description,
                "hwid": port.hwid,
                "vid": port.vid,
                "pid": port.pid,
                "serial_number": port.serial_number,
                "location": port.location,
                "manufacturer": port.manufacturer,
                "product": port.product,
                "interface": port.interface,
            }
        )
    return ports


def _list_windows_circuitpy_drives() -> list[dict[str, str]]:
    drives: list[dict[str, str]] = []
    bitmask = ctypes.windll.kernel32.GetLogicalDrives()

    for index, letter in enumerate(string.ascii_uppercase):
        if not bitmask & (1 << index):
            continue

        root = f"{letter}:\\"
        label = _get_windows_volume_label(root)
        if label.upper() == "CIRCUITPY":
            drives.append({"root": root, "label": label})

    return drives


def _get_windows_volume_label(root: str) -> str:
    volume_name = ctypes.create_unicode_buffer(261)
    filesystem_name = ctypes.create_unicode_buffer(261)
    serial_number = ctypes.c_ulong()
    max_component_length = ctypes.c_ulong()
    file_system_flags = ctypes.c_ulong()

    ok = ctypes.windll.kernel32.GetVolumeInformationW(
        ctypes.c_wchar_p(root),
        volume_name,
        ctypes.sizeof(volume_name),
        ctypes.byref(serial_number),
        ctypes.byref(max_component_length),
        ctypes.byref(file_system_flags),
        filesystem_name,
        ctypes.sizeof(filesystem_name),
    )
    return volume_name.value if ok else ""


def _list_posix_circuitpy_drives() -> list[dict[str, str]]:
    roots: list[Path] = []
    user = os.environ.get("USER")
    for parent in (Path("/Volumes"), Path("/media") / user if user else None, Path("/run/media") / user if user else None):
        if parent and parent.exists():
            roots.extend(path for path in parent.iterdir() if path.is_dir())

    return [{"root": str(path), "label": path.name} for path in roots if path.name.upper() == "CIRCUITPY"]
