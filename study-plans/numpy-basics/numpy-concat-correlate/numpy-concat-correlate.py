import numpy as np

def compare_correlations(a: list, b: list) -> np.ndarray:
    """
    Returns float64 correlation matrices for a, b, and their combined rows.
    """
    source_a = np.array(a, dtype=np.float64)
    source_b = np.array(b, dtype=np.float64)
    combined = np.concatenate([source_a, source_b], axis=0)
    R_a = np.corrcoef(source_a, rowvar=False)
    R_b = np.corrcoef(source_b, rowvar=False)
    R_combined = np.corrcoef(combined, rowvar=False)
    result = np.stack([R_a, R_b, R_combined])
    return result
    pass
