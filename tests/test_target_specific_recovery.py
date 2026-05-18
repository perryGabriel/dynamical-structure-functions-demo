from dsf_demo.dsf import matrix_is_zero, verify_transfer_identity
from dsf_demo.examples import target_specific_recovery_example
from dsf_demo.identifiability import construct_behavior_only_dsf, recover_qp_target_specific


def test_target_specific_recovery_reconstructs_transfer_function():
    data = target_specific_recovery_example().data
    H, Q, P = recover_qp_target_specific(data["G"])
    assert matrix_is_zero(H - data["H"])
    assert verify_transfer_identity(Q, P, data["G"])


def test_ambiguity_returns_without_target_specific_assumption():
    data = target_specific_recovery_example().data
    _, Q_target, P_target = recover_qp_target_specific(data["G"])
    Q_behavior, P_behavior = construct_behavior_only_dsf(data["G"])
    assert verify_transfer_identity(Q_behavior, P_behavior, data["G"])
    assert Q_behavior != Q_target
    assert P_behavior != P_target
