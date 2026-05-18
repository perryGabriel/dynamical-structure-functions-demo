"""Identifiability utilities for the target-specific DSF vignette."""

from __future__ import annotations

import sympy as sp

from .dsf import compute_transfer_from_dsf
from .symbolic import simplify_matrix


def recover_qp_target_specific(G: sp.MatrixBase) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    r"""Recover ``H=G^-1``, hollow ``Q``, and diagonal ``P`` under target specificity.

    For square invertible ``G`` and diagonal ``P``, the document's recovery formula is

    .. math::
        P_{ii} = 1/H_{ii}, \qquad Q_{ij} = -H_{ij}/H_{ii}, \quad i\ne j,

    where ``H=G^-1``.
    """
    G = sp.Matrix(G)
    if G.rows != G.cols:
        raise ValueError("Target-specific recovery requires a square transfer matrix G.")
    H = simplify_matrix(G.inv())
    p = G.rows
    P = sp.zeros(p, p)
    Q = sp.zeros(p, p)
    for i in range(p):
        if sp.simplify(H[i, i]) == 0:
            raise ValueError("Target-specific recovery requires nonzero diagonal entries of H=G^-1.")
        P[i, i] = sp.simplify(1 / H[i, i])
        for j in range(p):
            if i != j:
                Q[i, j] = sp.simplify(-H[i, j] / H[i, i])
    return simplify_matrix(H), simplify_matrix(Q), simplify_matrix(P)


def construct_behavior_only_dsf(G: sp.MatrixBase) -> tuple[sp.Matrix, sp.Matrix]:
    """Return the behavior-only DSF ``Q=0, P=G`` consistent with a transfer matrix."""
    G = simplify_matrix(sp.Matrix(G))
    return sp.zeros(G.rows, G.rows), G


def recovered_transfer(Q: sp.MatrixBase, P: sp.MatrixBase) -> sp.Matrix:
    """Convenience wrapper returning the transfer induced by a DSF."""
    return compute_transfer_from_dsf(Q, P)
