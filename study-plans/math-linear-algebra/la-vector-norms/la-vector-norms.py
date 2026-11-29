import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    arr=np.array(v,dtype=np.float64)
    a=np.abs(arr)
    s=np.sum(a)
    s2=np.linalg.norm(a)
    s3=np.max(a)
    return np.stack([s,s2,s3],axis=0)
    pass