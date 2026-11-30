import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 projection of u onto v.
    """
    u=np.array(u,dtype=np.float64)
    v=np.array(v,dtype=np.float64)
    a=np.dot(u,v)
    b=np.dot(v,v)
    return (a/b)*v
    pass