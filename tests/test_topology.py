import networkx as nx

from te_env.topology import build_nsfnet


def test_nsfnet_size():
    g = build_nsfnet()
    assert g.number_of_nodes() == 14
    assert g.number_of_edges() == 21


def test_nsfnet_is_connected():
    g = build_nsfnet()
    assert nx.is_connected(g)


def test_nsfnet_edge_attributes():
    g = build_nsfnet(capacity=50.0)
    for _, _, data in g.edges(data=True):
        assert data["capacity"] == 50.0
        assert data["weight"] == 1.0