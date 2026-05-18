from dsf_demo.dsf import matrix_is_zero, verify_transfer_identity
from dsf_demo.examples import same_transfer_different_dsfs_example


def test_distinct_dsfs_generate_same_transfer_function():
    data = same_transfer_different_dsfs_example().data
    assert verify_transfer_identity(data["QA"], data["PA"], data["G"])
    assert verify_transfer_identity(data["QB"], data["PB"], data["G"])
    assert matrix_is_zero(data["GA"] - data["GB"])
    assert data["QA"] != data["QB"]
