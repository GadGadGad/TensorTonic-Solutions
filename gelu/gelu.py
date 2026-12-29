import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=np.float32)
    erf = np.vectorize(math.erf)(x_arr / np.sqrt(2))
    gelu = 0.5 * x_arr * (1 + erf)

    return np.asarray(gelu, dtype=np.float32)