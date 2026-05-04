# Codex CircuitPython MCP

This project is a starter MCP server for giving Codex controlled access to local CircuitPython boards, especially on Windows where Thonny, USB serial devices, and `CIRCUITPY` drives are common parts of the workflow.

The first target is practical board support:

- discover mounted `CIRCUITPY` drives
- discover USB serial ports that may belong to CircuitPython boards
- read and write files on mounted CircuitPython drives with path confinement
- provide a small MCP surface that can be connected to Codex or another MCP client

The shared project chat was available only as the title `Codex Control Thonny Windows`; the conversation body was not exposed by the public page. This repo therefore starts from the implied goal and keeps the scope narrow until the missing details are pasted or otherwise made available.

## Setup

```powershell
uv sync
```

Run tests:

```powershell
uv run pytest
```

Run the MCP server over stdio:

```powershell
uv run circuitpython-mcp
```

For development with the MCP Inspector:

```powershell
uv run mcp dev src/circuitpython_mcp/server.py
```

## MCP Tools

`list_circuitpython_drives`

Returns mounted volumes that look like CircuitPython devices. On Windows this checks drive labels for `CIRCUITPY`. On other platforms it checks common removable-media mount locations.

`list_serial_ports`

Returns serial ports reported by `pyserial`, including description, hardware id, vendor id, product id, manufacturer, product, serial number, and location when available.

`read_board_file(root, path)`

Reads a UTF-8 text file from a discovered board root. The path is confined to the board root and cannot escape with `..` or an absolute path.

`write_board_file(root, path, content)`

Writes UTF-8 text to a board file, creating parent directories as needed. It uses the same root confinement as reads.

## Safety Model

The file tools require an explicit board root and reject paths that resolve outside that root. This keeps the server from becoming a general local filesystem tool. The initial implementation intentionally avoids reset, REPL execution, or serial writes until the expected Thonny/CircuitPython control flow is specified.

## Next Work

- confirm the exact workflow from the original chat
- decide whether this should control Thonny directly, replace parts of the Thonny workflow, or only coordinate board files and serial REPL
- add serial REPL tools after defining reset/interrupt/write safety rules
- add install notes for Codex MCP configuration once the server surface is stable
