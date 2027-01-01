import numpy as np
import pytest

from te_env.traffic import generate_traffic_matrix


def test_shape():
    m = generate_traffic_matrix(14, seed=0)
    assert m.shape == (14, 14)


def test_diagonal_is_zero():
    m = generate_traffic_matrix(14, seed=0)
    assert np.all(np.diag(m) == 0.0)


def test_values_in_range():
    m = generate_traffic_matrix(14, seed=0, low=1.0, high=10.0)
    off_diagonal = m[~np.eye(14, dtype=bool)]
    assert np.all(off_diagonal >= 1.0)
    assert np.all(off_diagonal < 10.0)


def test_same_seed_same_matrix():
    a = generate_traffic_matrix(14, seed=42)
    b = generate_traffic_matrix(14, seed=42)
    assert np.array_equal(a, b)


def test_different_seeds_differ():
    a = generate_traffic_matrix(14, seed=1)
    b = generate_traffic_matrix(14, seed=2)
    assert not np.array_equal(a, b)


def test_invalid_arguments_raise():
    with pytest.raises(ValueError):
        generate_traffic_matrix(1)
    with pytest.raises(ValueError):
        generate_traffic_matrix(14, low=5.0, high=2.0)