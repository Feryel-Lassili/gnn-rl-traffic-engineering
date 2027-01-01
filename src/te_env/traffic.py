import numpy as np


def generate_traffic_matrix(
    n_nodes: int,
    seed: int | None = None,
    low: float = 1.0,
    high: float = 10.0,
) -> np.ndarray:
    """Matrice de trafic n_nodes x n_nodes : matrix[i, j] = trafic de i vers j."""
    if n_nodes < 2:
        raise ValueError("n_nodes doit être >= 2")
    if not 0 <= low < high:
        raise ValueError("il faut 0 <= low < high")

    rng = np.random.default_rng(seed)
    matrix = rng.uniform(low, high, size=(n_nodes, n_nodes))
    np.fill_diagonal(matrix, 0.0)
    return matrix