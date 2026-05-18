"""Canonical examples that mirror the companion DSF document."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import sympy as sp

from .dsf import compute_transfer_from_dsf, derive_dsf
from .symbolic import simplify_matrix


@dataclass(frozen=True)
class SymbolicExample:
    """Named symbolic example with a dictionary payload."""

    name: str
    description: str
    data: dict[str, Any]


def hidden_state_manifest_edge_example() -> SymbolicExample:
    """Return the exact hidden-state-mediated edge example from the document."""
    s = sp.symbols("s")
    a, c, d, e, f, g = sp.symbols("a c d e f g", nonzero=True)

    A11 = sp.Matrix([[-a, 0], [e, -d]])
    A12 = sp.Matrix([[c], [0]])
    A21 = sp.Matrix([[0, g]])
    A22 = sp.Matrix([[-f]])
    B1 = sp.eye(2)
    B2 = sp.zeros(1, 2)

    derivation = derive_dsf(A11, A12, A21, A22, B1, B2, s)
    return SymbolicExample(
        name="hidden_state_manifest_edge",
        description=(
            "A hidden path y2 -> z -> y1 induces a nonzero DSF edge y2 -> y1 "
            "even though the direct manifest block A11 has no y2 -> y1 term."
        ),
        data={
            "s": s,
            "parameters": (a, c, d, e, f, g),
            "A11": A11,
            "A12": A12,
            "A21": A21,
            "A22": A22,
            "B1": B1,
            "B2": B2,
            "W": derivation.W,
            "V": derivation.V,
            "D": derivation.D,
            "Q": derivation.Q,
            "P": derivation.P,
            "G": derivation.G,
        },
    )


def same_transfer_different_dsfs_example() -> SymbolicExample:
    """Return two distinct DSFs that induce the same transfer function."""
    s = sp.symbols("s")
    G = sp.Matrix([[1 / (s + 1)], [1 / ((s + 1) * (s + 2))]])
    QA = sp.zeros(2, 2)
    PA = G
    QB = sp.Matrix([[0, 0], [1 / (s + 2), 0]])
    PB = sp.Matrix([[1 / (s + 1)], [0]])
    GA = compute_transfer_from_dsf(QA, PA)
    GB = compute_transfer_from_dsf(QB, PB)
    return SymbolicExample(
        name="same_transfer_different_dsfs",
        description="Two structurally distinct DSFs generate the same transfer function.",
        data={
            "s": s,
            "G": simplify_matrix(G),
            "QA": QA,
            "PA": simplify_matrix(PA),
            "QB": simplify_matrix(QB),
            "PB": simplify_matrix(PB),
            "GA": GA,
            "GB": GB,
        },
    )


def target_specific_recovery_example() -> SymbolicExample:
    """Return the target-specific identifiability example from the document."""
    s = sp.symbols("s")
    G = sp.Matrix(
        [
            [1 / (s + 1), 0],
            [1 / ((s + 1) * (s + 2)), 1 / (s + 2)],
        ]
    )
    H = simplify_matrix(G.inv())
    return SymbolicExample(
        name="target_specific_recovery",
        description=(
            "A square transfer matrix admits unique DSF recovery under the diagonal-P "
            "target-specific assumption."
        ),
        data={"s": s, "G": simplify_matrix(G), "H": H},
    )


def latent_complexity_example() -> SymbolicExample:
    """Return the simple latent-complexity realization vignette."""
    s = sp.symbols("s")
    Q = sp.zeros(2, 2)
    P = sp.Matrix([[1 / (s + 1)], [1 / (s + 1)]])
    G = compute_transfer_from_dsf(Q, P)

    one_state = {
        "A": sp.Matrix([[-1]]),
        "B": sp.Matrix([[1]]),
        "C": sp.Matrix([[1], [1]]),
        "D": sp.zeros(2, 1),
        "order": 1,
        "interpretation": "Transfer-minimal realization; both outputs read the same latent state.",
    }
    two_manifest_state = {
        "A": sp.diag(-1, -1),
        "B": sp.Matrix([[1], [1]]),
        "C": sp.eye(2),
        "D": sp.zeros(2, 1),
        "order": 2,
        "interpretation": "Manifest-preserving realization; y1 and y2 are distinct measured states.",
    }

    return SymbolicExample(
        name="latent_complexity",
        description=(
            "The transfer function can collapse manifest multiplicity that the DSF preserves. "
            "This is an illustrative vignette, not a general realization theorem."
        ),
        data={
            "s": s,
            "Q": Q,
            "P": simplify_matrix(P),
            "G": G,
            "one_state": one_state,
            "two_manifest_state": two_manifest_state,
        },
    )


def vulnerability_network_example() -> SymbolicExample:
    """Return a small DSF feedback network for link-vulnerability demonstrations."""
    s = sp.symbols("s")
    Q = sp.Matrix(
        [
            [0, sp.Rational(4, 5) / (s + 1), 0],
            [0, 0, sp.Rational(1, 2) / (s + 2)],
            [sp.Rational(2, 5) / (s + 1), 0, 0],
        ]
    )
    P = sp.eye(3)
    G = compute_transfer_from_dsf(Q, P)
    return SymbolicExample(
        name="vulnerability_network",
        description="A three-node cyclic DSF network used to rank attacked feedback links.",
        data={"s": s, "Q": simplify_matrix(Q), "P": P, "G": G},
    )
