import numpy as np

def eigendecompose(A: list) -> dict:
    """
    Returns sorted float64 eigenvalues and eigenvectors in a dictionary.
    """
    a=np.array(A,dtype=np.float64)
    b,c=np.linalg.eig(a)
    b_real=np.real(b).astype(np.float64)
    c_real=np.real(c).astype(np.float64)
    e=np.argsort(-np.abs(b_real))
    f=b_real[e]
    g=c_real[:,e]
    norm=np.linalg.norm(g,axis=0)
    norm=np.where(norm==0,1,norm)
    norm_vec=(g/norm).astype(np.float64)
    return {"eigenvalues":f, "eigenvectors":norm_vec}
    pass