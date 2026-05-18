"""Core symbolic DSF constructions and identity checks."""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .symbolic import is_zero_matrix, simplify_matrix


@dataclass(frozen=True)
class DSFDerivation:
    """Container for the canonical partially observed DSF construction."""

    W: sp.Matrix
    V: sp.Matrix
    D: sp.Matrix
    Q: sp.Matrix
    P: sp.Matrix
    G: sp.Matrix


def derive_wv(
    A11: sp.MatrixBase,
    A12: sp.MatrixBase,
    A21: sp.MatrixBase,
    A22: sp.MatrixBase,
    B1: sp.MatrixBase,
    B2: sp.MatrixBase,
    s: sp.Symbol,
) -> tuple[sp.Matrix, sp.Matrix]:
    r"""Derive the intermediate matrices ``W`` and ``V``.

    For the partially observed continuous-time LTI system

    .. math::
        \dot y = A_{11} y + A_{12} z + B_1 u,
        \qquad
        \dot z = A_{21} y + A_{22} z + B_2 u,

    eliminating hidden variables gives

    .. math::
        W = A_{11} + A_{12}(sI-A_{22})^{-1}A_{21},
        \quad
        V = B_1 + A_{12}(sI-A_{22})^{-1}B_2.
    """
    A11 = sp.Matrix(A11)
    A12 = sp.Matrix(A12)
    A21 = sp.Matrix(A21)
    A22 = sp.Matrix(A22)
    B1 = sp.Matrix(B1)
    B2 = sp.Matrix(B2)

    hidden_identity = sp.eye(A22.rows)
    resolvent = (s * hidden_identity - A22).inv()
    W = simplify_matrix(A11 + A12 * resolvent * A21)
    V = simplify_matrix(B1 + A12 * resolvent * B2)
    return W, V


def derive_qp(W: sp.MatrixBase, V: sp.MatrixBase, s: sp.Symbol) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    """Construct ``D``, ``Q``, and ``P`` from ``W`` and ``V``."""
    W = sp.Matrix(W)
    V = sp.Matrix(V)
    if W.rows != W.cols:
        raise ValueError("W must be square.")

    D = sp.diag(*[W[i, i] for i in range(W.rows)])
    local = s * sp.eye(W.rows) - D
    Q = simplify_matrix(local.inv() * (W - D))
    P = simplify_matrix(local.inv() * V)
    return simplify_matrix(D), Q, P


def compute_transfer_from_dsf(Q: sp.MatrixBase, P: sp.MatrixBase) -> sp.Matrix:
    """Compute ``G=(I-Q)^(-1)P`` for a DSF."""
    Q = sp.Matrix(Q)
    P = sp.Matrix(P)
    if Q.rows != Q.cols:
        raise ValueError("Q must be square.")
    if Q.rows != P.rows:
        raise ValueError("Q and P must have compatible row dimensions.")
    return simplify_matrix((sp.eye(Q.rows) - Q).inv() * P)


def derive_dsf(
    A11: sp.MatrixBase,
    A12: sp.MatrixBase,
    A21: sp.MatrixBase,
    A22: sp.MatrixBase,
    B1: sp.MatrixBase,
    B2: sp.MatrixBase,
    s: sp.Symbol,
) -> DSFDerivation:
    """Run the complete canonical DSF derivation and return all objects."""
    W, V = derive_wv(A11, A12, A21, A22, B1, B2, s)
    D, Q, P = derive_qp(W, V, s)
    G = compute_transfer_from_dsf(Q, P)
    return DSFDerivation(W=W, V=V, D=D, Q=Q, P=P, G=G)


def check_q_hollow(Q: sp.MatrixBase) -> bool:
    """Return ``True`` when the symbolic diagonal of ``Q`` is zero."""
    Q = sp.Matrix(Q)
    if Q.rows != Q.cols:
        return False
    return all(sp.simplify(Q[i, i]) == 0 for i in range(Q.rows))


def verify_transfer_identity(Q: sp.MatrixBase, P: sp.MatrixBase, G: sp.MatrixBase) -> bool:
    """Check whether ``G=(I-Q)^(-1)P`` holds symbolically."""
    computed = compute_transfer_from_dsf(Q, P)
    return is_zero_matrix(computed - sp.Matrix(G))


def matrix_is_zero(matrix: sp.MatrixBase) -> bool:
    """Re-export the symbolic matrix-zero check from a central module."""
    return is_zero_matrix(matrix)
