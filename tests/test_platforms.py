from __future__ import annotations

from circuitpython_mcp.platforms import get_drive_lister
from circuitpython_mcp.platforms import linux, macos, windows


def test_get_drive_lister_selects_windows():
    assert get_drive_lister("win32") is windows.list_circuitpython_drives


def test_get_drive_lister_selects_macos():
    assert get_drive_lister("darwin") is macos.list_circuitpython_drives


def test_get_drive_lister_selects_linux():
    assert get_drive_lister("linux") is linux.list_circuitpython_drives


def test_get_drive_lister_uses_linux_fallback():
    assert get_drive_lister("freebsd") is linux.list_circuitpython_drives


def test_linux_circuitpy_root_filter(tmp_path):
    circuitpy = tmp_path / "CIRCUITPY"
    other = tmp_path / "OTHER"
    circuitpy.mkdir()
    other.mkdir()

    assert linux._circuitpy_roots([circuitpy, other]) == [
        {"root": str(circuitpy), "label": "CIRCUITPY"}
    ]
