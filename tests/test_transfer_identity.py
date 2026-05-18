from dsf_demo.dsf import verify_transfer_identity
from dsf_demo.examples import vulnerability_network_example


def test_vulnerability_network_transfer_identity():
    example = vulnerability_network_example().data
    assert verify_transfer_identity(example["Q"], example["P"], example["G"])
