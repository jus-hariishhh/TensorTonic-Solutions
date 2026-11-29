import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a Python float.
    """
    a=np.array(A,dtype=np.float64)
    b=np.trace(a)
    return b
    pass