import numpy as np
def top_k(scores : np.ndarray, k: int) -> np.ndarray:
    if not isinstance(scores, np.ndarray):
        raise TypeError("scores must be a numpy array.")
    if scores.ndim != 1:
        raise ValueError("scores must be a 1-dimensional array.")
    if scores.size == 0:
        raise ValueError("scores array cannot be empty.")
    if k > len(scores):
        raise ValueError("k must be less than or equal to the length of scores.")
    if not isinstance(k, int):
       raise TypeError("k must be an integer.")
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    top_k_indices = np.argpartition(scores, -k)[-k:]
    top_k_indices_sorted = top_k_indices[np.argsort(scores[top_k_indices])[::-1]]
    return top_k_indices_sorted

import numpy as np


def normalize(vector: np.ndarray) -> np.ndarray:
    """Return the vector scaled to unit L2 norm."""
    if not isinstance(vector, np.ndarray):
        raise TypeError("Input must be a numpy array.")
    if vector.ndim != 1:
        raise ValueError("Input must be a 1-dimensional array.")
    norm = np.linalg.norm(vector)
    if norm == 0:
        raise ValueError("Cannot normalize a zero vector.")
    return vector / norm