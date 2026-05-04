from __future__ import annotations

import pytest

from circuitpython_mcp.board_files import read_text_file, resolve_board_path, write_text_file


def test_resolve_board_path_accepts_relative_path(tmp_path):
    resolved = resolve_board_path(tmp_path, "code.py")

    assert resolved == tmp_path / "code.py"


def test_resolve_board_path_rejects_absolute_path(tmp_path):
    with pytest.raises(ValueError, match="relative"):
        resolve_board_path(tmp_path, tmp_path / "code.py")


def test_resolve_board_path_rejects_parent_escape(tmp_path):
    with pytest.raises(ValueError, match="escapes"):
        resolve_board_path(tmp_path, "../outside.py")


def test_write_and_read_text_file(tmp_path):
    result = write_text_file(tmp_path, "lib/example.py", "print('hello')\n")

    assert result["bytes"] == 15
    assert read_text_file(tmp_path, "lib/example.py") == "print('hello')\n"
