import networkx as nx

NSFNET_EDGES = [
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 7), (2, 5), (3, 4),
    (3, 10), (4, 5), (4, 6), (5, 9), (5, 12), (6, 7), (7, 8),
    (8, 9), (8, 11), (8, 13), (10, 11), (10, 13), (11, 12), (12, 13),
]


def build_nsfnet(capacity: float = 100.0) -> nx.Graph:
    """Construit le réseau NSFNET : 14 nœuds, 21 liens."""
    g = nx.Graph()
    for u, v in NSFNET_EDGES:
        g.add_edge(u, v, capacity=capacity, weight=1.0)
    return g