import numpy as np

def matrix_determinant(A: list) -> float:
    """
    Returns the determinant as a Python float.
    """
    a=np.array(A,dtype=np.float64)
    b=np.linalg.det(a)
    return b
    pass