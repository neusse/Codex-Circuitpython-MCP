from __future__ import annotations

from typing import Any

from serial.tools import list_ports

from circuitpython_mcp.platforms import get_drive_lister


def list_circuitpython_drives() -> list[dict[str, str]]:
    return get_drive_lister()()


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
