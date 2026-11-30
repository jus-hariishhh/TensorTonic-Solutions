import numpy as np

def lu_decomposition(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays L and U.
    """
    a=np.array(A,dtype=np.float64)
    n=a.shape[0]
    l=np.eye(n,dtype=np.float64)
    u=np.zeros((n,n),dtype=np.float64)
    for k in range(n):
        for j in range(k,n):
            u[k,j]=a[k,j]-np.dot(l[k,:k],u[:k,j])
        for i in range(k+1,n):
            l[i,k]=(a[i,k]-np.dot(l[i,:k],u[:k,k]))/u[k,k]
    return {"L":l,"U":u}
    pass