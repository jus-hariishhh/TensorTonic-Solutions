import numpy as np

def linear_combination(vectors: list, coefficients: list) -> np.ndarray:
    """
    Returns the weighted sum as a float64 vector.
    """
    a=np.array(vectors,dtype=np.float64)
    b=np.array(coefficients,dtype=np.float64)
    c=np.multiply(a,b[:,None])
    d=np.sum(c,axis=0)
    return d
    pass