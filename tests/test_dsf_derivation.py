import sympy as sp

from dsf_demo.dsf import check_q_hollow, verify_transfer_identity
from dsf_demo.examples import hidden_state_manifest_edge_example
from dsf_demo.symbolic import is_zero_expr


def test_hidden_state_example_has_hollow_q_and_valid_transfer_identity():
    example = hidden_state_manifest_edge_example().data
    assert check_q_hollow(example["Q"])
    assert verify_transfer_identity(example["Q"], example["P"], example["G"])


def test_hidden_state_induces_manifest_edge_not_present_directly_in_A11():
    example = hidden_state_manifest_edge_example().data
    assert is_zero_expr(example["A11"][0, 1])
    assert not is_zero_expr(example["Q"][0, 1])
