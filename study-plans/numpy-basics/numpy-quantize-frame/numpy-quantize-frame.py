import numpy as np

def quantize_and_frame(data: list, decimals: int, pad_width: int) -> np.ndarray:
    """
    Returns float64 slices of rounded, floored, and ceiling-rounded values with zero borders.
    """
    arr=np.array(data,dtype=np.float64)
    a=np.round(arr,decimals)
    b=np.floor(arr)
    c=np.ceil(arr)
    a1=np.pad(a,(pad_width),mode="constant")
    b1=np.pad(b,(pad_width),mode="constant")
    c1=np.pad(c,(pad_width),mode="constant")
    return np.stack([a1,b1,c1],axis=0)
    pass
