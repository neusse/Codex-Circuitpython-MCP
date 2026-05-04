from __future__ import annotations

import time
from typing import Any

import serial

from circuitpython_mcp.devices import list_serial_ports


def default_serial_port() -> str:
    ports = list_serial_ports()
    if not ports:
        raise ValueError("No serial ports were found.")
    if len(ports) > 1:
        names = ", ".join(str(port["device"]) for port in ports)
        raise ValueError(f"Multiple serial ports were found; pass port explicitly: {names}")
    return str(ports[0]["device"])


def normalize_serial_port(port: str | None) -> str:
    return port or default_serial_port()


def read_serial(port: str | None = None, duration_seconds: float = 1.0) -> dict[str, Any]:
    serial_port = normalize_serial_port(port)
    output = _read_for(serial_port, duration_seconds)
    return {"port": serial_port, "output": output}


def interrupt_serial(port: str | None = None, read_seconds: float = 1.0) -> dict[str, Any]:
    serial_port = normalize_serial_port(port)
    with serial.Serial(serial_port, 115200, timeout=0.1, write_timeout=1) as ser:
        ser.write(b"\x03")
        time.sleep(read_seconds)
        output = _read_available(ser)
    return {"port": serial_port, "sent": "ctrl-c", "output": output}


def reset_board(port: str | None = None, read_seconds: float = 2.0) -> dict[str, Any]:
    serial_port = normalize_serial_port(port)
    with serial.Serial(serial_port, 115200, timeout=0.1, write_timeout=1) as ser:
        ser.write(b"\x03")
        time.sleep(0.2)
        ser.write(b"\x03")
        time.sleep(0.2)
        ser.write(b"\x04")
        time.sleep(read_seconds)
        output = _read_available(ser)
    return {"port": serial_port, "sent": "ctrl-c ctrl-c ctrl-d", "output": output}


def _read_for(port: str, duration_seconds: float) -> str:
    with serial.Serial(port, 115200, timeout=0.1, write_timeout=1) as ser:
        deadline = time.time() + max(duration_seconds, 0)
        chunks: list[bytes] = []
        while time.time() < deadline:
            data = ser.read(4096)
            if data:
                chunks.append(data)
            else:
                time.sleep(0.05)
    return b"".join(chunks).decode("utf-8", errors="replace")


def _read_available(ser: serial.Serial) -> str:
    chunks: list[bytes] = []
    while True:
        data = ser.read(4096)
        if not data:
            break
        chunks.append(data)
    return b"".join(chunks).decode("utf-8", errors="replace")
