import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    a=np.array(A,dtype=np.float64)
    b=np.array(x,dtype=np.float64)
    c=np.multiply(a,b)
    d=np.sum(c,axis=1)
    return d
    pass