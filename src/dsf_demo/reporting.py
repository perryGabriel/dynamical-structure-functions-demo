"""Artifact-writing helpers for the notebook and tests."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import sympy as sp

from .symbolic import matrix_to_latex


ARTIFACT_SUBDIRS = ("figures", "tables", "symbolic", "csv", "json", "logs")


def ensure_artifact_tree(root: str | Path) -> dict[str, Path]:
    """Create the canonical artifacts tree and return a mapping of subdirectories."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    paths = {"root": root}
    for subdir in ARTIFACT_SUBDIRS:
        path = root / subdir
        path.mkdir(parents=True, exist_ok=True)
        paths[subdir] = path
    return paths


def save_json(payload: dict[str, Any], path: str | Path) -> Path:
    """Save JSON using a stable, human-readable encoding."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True, default=str)
        handle.write("\n")
    return path


def save_dataframe(df: pd.DataFrame, path: str | Path) -> Path:
    """Save a DataFrame as CSV without the index column."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def save_symbolic_matrix_latex(matrix: sp.MatrixBase, path: str | Path, *, label: str | None = None) -> Path:
    """Save a symbolic matrix as a small standalone LaTeX fragment."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    latex_body = matrix_to_latex(matrix)
    text = latex_body if label is None else f"{label} = {latex_body}"
    path.write_text(text + "\n", encoding="utf-8")
    return path


def save_text(text: str, path: str | Path) -> Path:
    """Save plain text or Markdown."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def run_manifest(**extra: Any) -> dict[str, Any]:
    """Build a reproducibility manifest with a UTC timestamp plus supplied metadata."""
    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    manifest.update(extra)
    return manifest
