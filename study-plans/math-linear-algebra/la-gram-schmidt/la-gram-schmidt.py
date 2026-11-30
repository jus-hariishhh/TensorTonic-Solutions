import numpy as np

def gram_schmidt(vectors: list) -> np.ndarray:
    """
    Returns a float64 array whose rows form the ordered orthonormal basis.
    """
    V = np.asarray(vectors, dtype=np.float64)
    k, _ = V.shape
    Q = np.zeros_like(V, dtype=np.float64)

    for i in range(k):
        u = V[i].copy()
        for j in range(i):
            u = u - np.dot(u, Q[j]) * Q[j]
        norm = np.linalg.norm(u)
        Q[i] = u / norm

    return Q
    pass