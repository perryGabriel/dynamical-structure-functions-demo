"""Symbolic utilities used throughout the DSF demonstrations."""

from __future__ import annotations

from typing import Iterable

import sympy as sp


def simplify_expr(expr: sp.Expr) -> sp.Expr:
    """Return a rationally simplified SymPy expression."""
    return sp.cancel(sp.factor(sp.simplify(expr)))


def simplify_matrix(matrix: sp.MatrixBase) -> sp.Matrix:
    """Apply :func:`simplify_expr` entrywise to a symbolic matrix."""
    return sp.Matrix(matrix).applyfunc(simplify_expr)


def matrix_difference(left: sp.MatrixBase, right: sp.MatrixBase) -> sp.Matrix:
    """Return a simplified symbolic matrix difference."""
    return simplify_matrix(sp.Matrix(left) - sp.Matrix(right))


def is_zero_expr(expr: sp.Expr) -> bool:
    """Conservatively decide whether an expression simplifies to zero."""
    simplified = simplify_expr(expr)
    return bool(simplified == 0)


def is_zero_matrix(matrix: sp.MatrixBase) -> bool:
    """Return ``True`` when every entry of ``matrix`` simplifies to zero."""
    return all(is_zero_expr(entry) for entry in sp.Matrix(matrix))


def nonzero_support(matrix: sp.MatrixBase) -> list[tuple[int, int]]:
    """Return ``(row, col)`` indices whose entries are not symbolically zero."""
    mat = sp.Matrix(matrix)
    support: list[tuple[int, int]] = []
    for i in range(mat.rows):
        for j in range(mat.cols):
            if not is_zero_expr(mat[i, j]):
                support.append((i, j))
    return support


def matrix_to_latex(matrix: sp.MatrixBase) -> str:
    """Return a LaTeX representation of a symbolic matrix."""
    return sp.latex(simplify_matrix(sp.Matrix(matrix)))


def latex_aligned_equations(equations: Iterable[tuple[str, sp.MatrixBase | sp.Expr]]) -> str:
    """Render named symbolic objects as an ``aligned`` LaTeX block."""
    rendered = []
    for name, obj in equations:
        rendered.append(f"{name} &= {sp.latex(obj)}")
    return "\\begin{aligned}\n" + " \\\\\n".join(rendered) + "\n\\end{aligned}"
