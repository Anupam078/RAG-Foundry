import numpy as np
import pytest

from rag.mathutil import normalize, top_k


def test_top_k_returns_indices_in_descending_score_order():
    scores = np.array([0.25, 0.91, 0.43, 0.78, 0.62])

    result = top_k(scores, 3)

    assert result.tolist() == [1, 3, 4]


def test_top_k_with_k_equal_to_one():
    scores = np.array([0.2, 0.9, 0.5])

    result = top_k(scores, 1)

    assert result.tolist() == [1]


def test_top_k_with_k_equal_to_array_length():
    scores = np.array([0.2, 0.9, 0.5])

    result = top_k(scores, 3)

    assert result.tolist() == [1, 2, 0]


def test_top_k_rejects_zero_k():
    scores = np.array([0.2, 0.9, 0.5])

    with pytest.raises(ValueError):
        top_k(scores, 0)

def test_normalize_returns_unit_vector():
    vector = np.array([3.0, 4.0])
    normalized_vector = normalize(vector)
    expected_vector = np.array([0.6, 0.8])
    np.testing.assert_allclose(normalized_vector, expected_vector)

def test_normalize_rejects_zero_vector():
    zero_vector = np.array([0.0, 0.0])
    with pytest.raises(ValueError):
        normalize(zero_vector)

def test_normalize_returns_approximately_unit_length_vector():
    vector = np.array([1.0, 2.0, 3.0])
    normalized_vector = normalize(vector)
    length = np.linalg.norm(normalized_vector)
    assert np.isclose(length, 1.0)