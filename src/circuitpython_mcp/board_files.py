from __future__ import annotations

from pathlib import Path


def resolve_board_path(root: str | Path, relative_path: str | Path) -> Path:
    """Resolve a board path and reject escapes outside the mounted board root."""
    root_path = Path(root).expanduser().resolve()
    requested = Path(relative_path)

    if requested.is_absolute():
        raise ValueError("Board file paths must be relative to the board root.")

    resolved = (root_path / requested).resolve()

    try:
        resolved.relative_to(root_path)
    except ValueError as exc:
        raise ValueError("Board file path escapes the board root.") from exc

    return resolved


def read_text_file(root: str | Path, relative_path: str | Path) -> str:
    path = resolve_board_path(root, relative_path)
    return path.read_text(encoding="utf-8")


def write_text_file(root: str | Path, relative_path: str | Path, content: str) -> dict[str, str | int]:
    path = resolve_board_path(root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return {"path": str(path), "bytes": len(content.encode("utf-8"))}
