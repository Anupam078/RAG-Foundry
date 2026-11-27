import numpy as np
def top_k(scores : np.ndarray, k: int) -> np.ndarray:
    top_k_indices = np.argpartition(scores, -k)[-k:]
    top_k_incdices_sorted = top_k_indices[np.argsort(scores[top_k_indices])[::-1]]
    return top_k_incdices_sorted