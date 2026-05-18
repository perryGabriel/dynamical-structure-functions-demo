"""Visualization helpers for DSF graphs, tables, and vulnerability summaries."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
import sympy as sp

from .symbolic import is_zero_expr


def save_dataframe_image(df: pd.DataFrame, path: str | Path, title: str | None = None) -> Path:
    """Render a compact DataFrame as a PNG table."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig_width = max(7, min(18, 1.8 * max(1, len(df.columns))))
    fig_height = max(2.5, 0.48 * (len(df) + 2))
    fig, ax = plt.subplots(figsize=(fig_width, fig_height))
    ax.axis("off")
    if title:
        ax.set_title(title, pad=12)
    table = ax.table(
        cellText=df.astype(str).values,
        colLabels=list(df.columns),
        loc="center",
        cellLoc="left",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(8)
    table.scale(1.0, 1.3)
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path


def draw_edge_list_graph(
    edges: Iterable[tuple[str, str]],
    path: str | Path,
    *,
    title: str,
    node_order: Sequence[str] | None = None,
) -> Path:
    """Draw a directed graph from an edge list and save it."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    graph = nx.DiGraph()
    if node_order is not None:
        graph.add_nodes_from(node_order)
    graph.add_edges_from(edges)
    if node_order is None:
        node_order = list(graph.nodes)
    positions = nx.circular_layout(graph)
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    nx.draw_networkx(
        graph,
        pos=positions,
        ax=ax,
        arrows=True,
        with_labels=True,
        node_size=1900,
        font_size=10,
        arrowsize=22,
        width=1.8,
    )
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path


def draw_signal_graph_from_q(
    Q: sp.MatrixBase,
    path: str | Path,
    *,
    node_names: Sequence[str] | None = None,
    title: str = "DSF manifest signal graph",
) -> Path:
    """Draw the directed manifest-signal graph encoded by nonzero ``Q`` entries."""
    Q = sp.Matrix(Q)
    if node_names is None:
        node_names = [f"y{i + 1}" for i in range(Q.rows)]
    edges: list[tuple[str, str]] = []
    for target in range(Q.rows):
        for source in range(Q.cols):
            if target != source and not is_zero_expr(Q[target, source]):
                edges.append((node_names[source], node_names[target]))
    return draw_edge_list_graph(edges, path, title=title, node_order=node_names)


def draw_vulnerability_heatmap(
    df: pd.DataFrame,
    path: str | Path,
    *,
    n_nodes: int,
    title: str = "Approximate DSF link vulnerability",
) -> Path:
    """Render a source-by-target vulnerability heat map from a summary table."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    matrix = np.full((n_nodes, n_nodes), np.nan)
    for row in df.itertuples(index=False):
        matrix[int(row.target) - 1, int(row.source) - 1] = float(row.approx_hinf)
    fig, ax = plt.subplots(figsize=(6.2, 5.4))
    image = ax.imshow(matrix)
    ax.set_xticks(range(n_nodes), labels=[f"source y{i + 1}" for i in range(n_nodes)])
    ax.set_yticks(range(n_nodes), labels=[f"target y{i + 1}" for i in range(n_nodes)])
    ax.set_title(title)
    cbar = fig.colorbar(image, ax=ax)
    cbar.set_label("frequency-grid approximation of ||M||∞")
    for i in range(n_nodes):
        for j in range(n_nodes):
            if np.isfinite(matrix[i, j]):
                ax.text(j, i, f"{matrix[i, j]:.3f}", ha="center", va="center")
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path


def draw_frequency_magnitude(
    expr: sp.Expr,
    s: sp.Symbol,
    path: str | Path,
    *,
    omega_grid: Iterable[float] | None = None,
    title: str = "Return-map magnitude across frequency",
) -> Path:
    """Plot ``|expr(jω)|`` over a logarithmic frequency grid."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if omega_grid is None:
        omega_grid = np.logspace(-3, 3, 1200)
    grid = np.asarray(list(omega_grid), dtype=float)
    fun = sp.lambdify(s, expr, modules="numpy")
    magnitude = np.abs(np.asarray(fun(1j * grid), dtype=complex))
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    ax.semilogx(grid, magnitude)
    ax.set_xlabel("ω")
    ax.set_ylabel("|M(jω)|")
    ax.set_title(title)
    ax.grid(True, which="both", linewidth=0.4)
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path
