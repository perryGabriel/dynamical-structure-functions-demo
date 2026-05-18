from pathlib import Path

import pandas as pd
import sympy as sp

from dsf_demo.reporting import ensure_artifact_tree, save_dataframe, save_json, save_symbolic_matrix_latex


def test_reporting_helpers_create_expected_artifacts(tmp_path: Path):
    tree = ensure_artifact_tree(tmp_path / "artifacts")
    matrix_path = save_symbolic_matrix_latex(sp.eye(2), tree["symbolic"] / "identity.tex", label="I")
    csv_path = save_dataframe(pd.DataFrame({"a": [1, 2]}), tree["tables"] / "small.csv")
    json_path = save_json({"ok": True}, tree["json"] / "manifest.json")
    assert matrix_path.exists()
    assert csv_path.exists()
    assert json_path.exists()
