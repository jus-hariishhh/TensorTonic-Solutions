import numpy as np

def matrix_rank(A: list) -> int:
    """
    Returns the numerical rank as a Python integer.
    """
    matrix = np.asarray(A, dtype=np.float64)
    singular_values = np.linalg.svd(matrix, compute_uv=False)
    tolerance = max(matrix.shape) * singular_values[0] * np.finfo(np.float64).eps
    return int(np.count_nonzero(singular_values > tolerance))
    pass