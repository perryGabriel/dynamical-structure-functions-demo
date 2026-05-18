"""Simple realization-order comparisons used in the DSF notebook."""

from __future__ import annotations

from typing import Any

import pandas as pd


def realization_order_table(one_state: dict[str, Any], two_manifest_state: dict[str, Any]) -> pd.DataFrame:
    """Build a human-readable comparison table for two realization vignettes."""
    rows = []
    for label, realization in [
        ("transfer-minimal", one_state),
        ("manifest-preserving", two_manifest_state),
    ]:
        rows.append(
            {
                "realization": label,
                "state_order": realization["order"],
                "interpretation": realization["interpretation"],
            }
        )
    return pd.DataFrame(rows)
