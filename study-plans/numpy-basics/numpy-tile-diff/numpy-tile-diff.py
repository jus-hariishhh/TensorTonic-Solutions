import numpy as np

def tile_diff(data: list, reps: int) -> np.ndarray:
    """
    Returns float64 slices of tiled values and next-row differences with a final zero row.
    """
    arr=np.array(data,dtype=np.float64)
    a=np.tile(arr,(reps,1))
    b=np.diff(a,n=1,axis=0)
    c=np.pad(b,((0,1),(0,0)))
    return np.stack([a,c],axis=0)
    pass
