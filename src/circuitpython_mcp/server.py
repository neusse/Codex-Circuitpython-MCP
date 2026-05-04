from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from circuitpython_mcp.board_files import (
    list_board_files,
    normalize_board_root,
    read_text_file,
    write_text_file,
)
from circuitpython_mcp.devices import list_circuitpython_drives as discover_circuitpython_drives
from circuitpython_mcp.devices import list_serial_ports as discover_serial_ports
from circuitpython_mcp.serial_tools import interrupt_serial, read_serial, reset_board

mcp = FastMCP("CircuitPython MCP")


@mcp.tool()
def list_circuitpython_drives() -> list[dict[str, str]]:
    """List mounted CircuitPython board drives."""
    return discover_circuitpython_drives()


@mcp.tool()
def list_serial_ports() -> list[dict[str, object]]:
    """List local serial ports that may include CircuitPython boards."""
    return discover_serial_ports()


@mcp.tool()
def read_board_file(root: str, path: str) -> str:
    """Read a UTF-8 text file from a CircuitPython board root."""
    return read_text_file(root, path)


@mcp.tool()
def write_board_file(root: str, path: str, content: str) -> dict[str, str | int]:
    """Write a UTF-8 text file under a CircuitPython board root."""
    return write_text_file(root, path, content)


@mcp.tool()
def pico_status() -> dict[str, object]:
    """Return detected CircuitPython drive, serial port, and boot information."""
    drives = discover_circuitpython_drives()
    ports = discover_serial_ports()
    boot_out = None
    if len(drives) == 1:
        try:
            boot_out = read_text_file(drives[0]["root"], "boot_out.txt")
        except OSError:
            boot_out = None
    return {"drives": drives, "serial_ports": ports, "boot_out": boot_out}


@mcp.tool()
def pico_deploy_code(content: str, root: str | None = None) -> dict[str, str | int]:
    """Deploy content to code.py on the CircuitPython drive."""
    return write_text_file(normalize_board_root(root), "code.py", content)


@mcp.tool()
def pico_deploy_file(path: str, content: str, root: str | None = None) -> dict[str, str | int]:
    """Deploy a UTF-8 text file to the CircuitPython drive."""
    return write_text_file(normalize_board_root(root), path, content)


@mcp.tool()
def pico_reset(port: str | None = None, read_seconds: float = 2.0) -> dict[str, object]:
    """Soft-reset the CircuitPython board over serial with Ctrl-C, Ctrl-C, Ctrl-D."""
    return reset_board(port, read_seconds)


@mcp.tool()
def pico_serial_read(port: str | None = None, duration_seconds: float = 1.0) -> dict[str, object]:
    """Read serial output from the CircuitPython board."""
    return read_serial(port, duration_seconds)


@mcp.tool()
def pico_serial_interrupt(port: str | None = None, read_seconds: float = 1.0) -> dict[str, object]:
    """Send Ctrl-C to interrupt the running CircuitPython program."""
    return interrupt_serial(port, read_seconds)


@mcp.tool()
def pico_list_files(
    root: str | None = None,
    path: str = ".",
    recursive: bool = False,
) -> list[dict[str, str | int | bool | None]]:
    """List files on the CircuitPython drive."""
    return list_board_files(root, path, recursive)


@mcp.tool()
def pico_read_file(path: str, root: str | None = None) -> str:
    """Read a UTF-8 text file from the CircuitPython drive."""
    return read_text_file(normalize_board_root(root), path)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
