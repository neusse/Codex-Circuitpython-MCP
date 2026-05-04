from __future__ import annotations

import ctypes
import string


def list_circuitpython_drives() -> list[dict[str, str]]:
    drives: list[dict[str, str]] = []
    bitmask = ctypes.windll.kernel32.GetLogicalDrives()

    for index, letter in enumerate(string.ascii_uppercase):
        if not bitmask & (1 << index):
            continue

        root = f"{letter}:\\"
        label = get_volume_label(root)
        if label.upper() == "CIRCUITPY":
            drives.append({"root": root, "label": label})

    return drives


def get_volume_label(root: str) -> str:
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
