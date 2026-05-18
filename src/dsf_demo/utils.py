"""Small generic helpers for the DSF demo repository."""

from __future__ import annotations

from pathlib import Path


def discover_repo_root(start: str | Path | None = None) -> Path:
    """Find the repository root by searching upward for ``pyproject.toml``."""
    current = Path(start or Path.cwd()).resolve()
    if current.is_file():
        current = current.parent
    for candidate in [current, *current.parents]:
        if (candidate / "pyproject.toml").exists():
            return candidate
    raise FileNotFoundError("Could not locate repository root containing pyproject.toml.")
