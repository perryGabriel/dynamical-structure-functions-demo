from dsf_demo.examples import latent_complexity_example
from dsf_demo.realization import realization_order_table


def test_latent_complexity_orders_match_vignette():
    data = latent_complexity_example().data
    assert data["one_state"]["order"] == 1
    assert data["two_manifest_state"]["order"] == 2
    table = realization_order_table(data["one_state"], data["two_manifest_state"])
    assert set(table["state_order"].tolist()) == {1, 2}
