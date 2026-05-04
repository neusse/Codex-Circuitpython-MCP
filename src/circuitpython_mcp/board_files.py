from __future__ import annotations

from pathlib import Path

from circuitpython_mcp.devices import list_circuitpython_drives


def default_board_root() -> str:
    drives = list_circuitpython_drives()
    if not drives:
        raise ValueError("No CIRCUITPY drive was found.")
    if len(drives) > 1:
        roots = ", ".join(drive["root"] for drive in drives)
        raise ValueError(f"Multiple CIRCUITPY drives were found; pass root explicitly: {roots}")
    return drives[0]["root"]


def normalize_board_root(root: str | Path | None) -> str | Path:
    return root if root is not None else default_board_root()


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


def list_board_files(
    root: str | Path | None = None,
    path: str | Path = ".",
    recursive: bool = False,
) -> list[dict[str, str | int | bool | None]]:
    board_root = normalize_board_root(root)
    start = resolve_board_path(board_root, path)
    if not start.exists():
        raise FileNotFoundError(str(start))

    items = start.rglob("*") if recursive and start.is_dir() else start.iterdir() if start.is_dir() else [start]
    results: list[dict[str, str | int | bool | None]] = []
    root_path = Path(board_root).expanduser().resolve()

    for item in sorted(items, key=lambda entry: str(entry).lower()):
        stat = item.stat()
        results.append(
            {
                "path": str(item.relative_to(root_path)),
                "name": item.name,
                "is_dir": item.is_dir(),
                "size": None if item.is_dir() else stat.st_size,
                "modified": str(stat.st_mtime),
            }
        )

    return results
