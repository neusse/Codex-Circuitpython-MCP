from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from circuitpython_mcp.board_files import read_text_file, write_text_file
from circuitpython_mcp.devices import list_circuitpython_drives as discover_circuitpython_drives
from circuitpython_mcp.devices import list_serial_ports as discover_serial_ports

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


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
