import numpy as np

def low_rank_approximation(A: list, r: int) -> np.ndarray:
    """
    Returns the best rank-r float64 approximation.
    """
    a=np.array(A,dtype=np.float64)
    U,S,Vt=np.linalg.svd(a,full_matrices=False)
    u=U[:,:r]
    s=S[:r]
    vt=Vt[:r,:]
    a=u*s
    return np.dot(a,vt)
    pass