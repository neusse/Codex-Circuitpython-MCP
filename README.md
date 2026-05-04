# Codex CircuitPython MCP

This project is a starter MCP server for giving Codex controlled access to local CircuitPython boards, especially on Windows where Thonny, USB serial devices, and `CIRCUITPY` drives are common parts of the workflow.

The first target is practical board support:

- discover mounted `CIRCUITPY` drives
- discover USB serial ports that may belong to CircuitPython boards
- read and write files on mounted CircuitPython drives with path confinement
- interrupt, reset, and read serial output from the board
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

Quick inventory:

| Tool | Short description |
| --- | --- |
| `pico_status` | Show detected board drives, serial ports, and board boot information. |
| `pico_deploy_code` | Replace `code.py` on the CircuitPython drive. |
| `pico_deploy_file` | Write a named UTF-8 file to the CircuitPython drive. |
| `pico_reset` | Soft-reset the board over serial with Ctrl-C/Ctrl-D. |
| `pico_serial_read` | Read serial output for a short time window. |
| `pico_serial_interrupt` | Send Ctrl-C to stop the running board program. |
| `pico_list_files` | List files and directories on the CircuitPython drive. |
| `pico_read_file` | Read a UTF-8 file from the CircuitPython drive. |
| `list_circuitpython_drives` | Compatibility alias to list mounted `CIRCUITPY` drives. |
| `list_serial_ports` | Compatibility alias to list local serial ports. |
| `read_board_file` | Compatibility alias to read a board file by explicit root. |
| `write_board_file` | Compatibility alias to write a board file by explicit root. |

These are the Pico-focused tools expected from the original project direction:

`pico_status`

Returns detected `CIRCUITPY` drives, serial ports, and `boot_out.txt` content when exactly one board drive is present.

`pico_deploy_code(content, root=None)`

Writes text to `code.py` on the CircuitPython drive. If `root` is omitted, the server uses the only detected `CIRCUITPY` drive.

`pico_deploy_file(path, content, root=None)`

Writes a UTF-8 text file to the CircuitPython drive. The path is confined to the board root.

`pico_reset(port=None, read_seconds=2.0)`

Soft-resets the CircuitPython board over serial by sending Ctrl-C, Ctrl-C, then Ctrl-D. If `port` is omitted, the server uses the only detected serial port.

`pico_serial_read(port=None, duration_seconds=1.0)`

Reads serial output for the requested duration.

`pico_serial_interrupt(port=None, read_seconds=1.0)`

Sends Ctrl-C to interrupt the running CircuitPython program and returns any serial output captured afterward.

`pico_list_files(root=None, path=".", recursive=False)`

Lists files and directories on the CircuitPython drive. The path is confined to the board root.

`pico_read_file(path, root=None)`

Reads a UTF-8 text file from the CircuitPython drive. The path is confined to the board root.

Compatibility aliases are also exposed:

`list_circuitpython_drives`

Returns mounted volumes that look like CircuitPython devices. On Windows this checks drive labels for `CIRCUITPY`. On other platforms it checks common removable-media mount locations.

`list_serial_ports`

Returns serial ports reported by `pyserial`, including description, hardware id, vendor id, product id, manufacturer, product, serial number, and location when available.

`read_board_file(root, path)`

Reads a UTF-8 text file from a discovered board root. The path is confined to the board root and cannot escape with `..` or an absolute path.

`write_board_file(root, path, content)`

Writes UTF-8 text to a board file, creating parent directories as needed. It uses the same root confinement as reads.

## Safety Model

The file tools reject paths that resolve outside the board root. This keeps the server from becoming a general local filesystem tool. Serial tools are limited to read, interrupt, and soft reset; there is not yet a general arbitrary REPL execution tool.

## Next Work

- confirm the exact workflow from the original chat
- decide whether this should control Thonny directly, replace parts of the Thonny workflow, or only coordinate board files and serial REPL
- decide whether to add a guarded REPL command tool
- add install notes for Codex MCP configuration once the server surface is stable
