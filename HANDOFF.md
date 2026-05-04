# Codex CircuitPython MCP Handoff

## Last Updated

- Local: 2026-05-03T18:47:53-07:00 America/Los_Angeles
- UTC: 2026-05-04T01:47:53Z

## Current State

- Project folder: `C:\Users\georg\Codex_Projects\Codex-Circuitpython-MCP`
- The folder had no `HANDOFF.md` when work started.
- The folder was not a Git repository; it has now been initialized with `git init`.
- The shared ChatGPT link loaded only page metadata and the visible title `Codex Control Thonny Windows`; the conversation body was not accessible through the text fetch.
- A starter Python MCP project has been created with a guarded CircuitPython device/file surface.

## Implemented

- `pyproject.toml` using `uv`, `mcp[cli]`, and `pyserial`
- `src/circuitpython_mcp/server.py` with FastMCP tools
- `src/circuitpython_mcp/devices.py` for `CIRCUITPY` drive and serial-port discovery
- `src/circuitpython_mcp/platforms/` for Windows, Linux, and macOS drive discovery adapters
- `src/circuitpython_mcp/board_files.py` for root-confined text file reads/writes
- `src/circuitpython_mcp/serial_tools.py` for serial read, interrupt, and soft reset
- Pico-specific MCP tools: `pico_status`, `pico_deploy_code`, `pico_deploy_file`, `pico_reset`, `pico_serial_read`, `pico_serial_interrupt`, `pico_list_files`, `pico_read_file`
- `docs/assets/circuitpython-mcp-banner.svg` for the GitHub README hero graphic
- README install instructions for registering the server with `codex mcp add`
- tests for file confinement behavior
- `README.md`, `.gitignore`, and this handoff

## Validation

Completed on 2026-05-03:

```powershell
uv sync
uv run pytest
uv run ruff check .
```

Results: dependency sync completed, 4 tests passed, and Ruff reported all checks passed.

Completed after adding Pico-specific tools:

```powershell
uv run pytest
uv run ruff check .
uv run python -c "from circuitpython_mcp.server import pico_status; print(pico_status().keys())"
```

Results: 4 tests passed, Ruff reported all checks passed, and `pico_status` imported and returned `drives`, `serial_ports`, and `boot_out`.

Completed after adding Windows/Linux/macOS platform adapters:

```powershell
uv run pytest
uv run ruff check .
uv run python -c "from circuitpython_mcp.devices import list_circuitpython_drives, list_serial_ports; from circuitpython_mcp.platforms import get_drive_lister; print(get_drive_lister().__module__); print(list_circuitpython_drives()); print([port['device'] for port in list_serial_ports()])"
```

Results: 9 tests passed, Ruff reported all checks passed, Windows adapter selected on this machine, and the current board was still detected at `G:\` with serial `COM12`.

## Known Gaps

- The original chat contents need to be pasted or exported if there were specific design decisions beyond the title.
- No arbitrary serial REPL command tool is included yet. That needs explicit safety rules because it can change board state.
- The README now documents Codex MCP client setup, but this machine-local config still has to be run by each user on each machine.

## Immediate Resume Steps

1. Run `uv sync`.
2. Run `uv run pytest`.
3. Run `codex mcp add circuitpython-pico -- uv --directory "<repo path>" run circuitpython-mcp` on any machine that should expose the MCP tools.
4. Connect a CircuitPython board and verify the `pico_*` tools through MCP Inspector or a new Codex session.
5. Decide whether the next control layer should include a guarded serial REPL command tool or workflow integration.
