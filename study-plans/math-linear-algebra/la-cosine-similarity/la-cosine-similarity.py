import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a float.
    """
    a=np.array(a,dtype=np.float64)
    b=np.array(b,dtype=np.float64)
    c=np.dot(a,b)
    a1=np.linalg.norm(a)
    b1=np.linalg.norm(b)
    z=(a1*b1)
    if z==0:
        return 0
    else:
        return c/z
    pass