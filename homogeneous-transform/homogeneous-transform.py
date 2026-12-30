import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    T_arr = np.asarray(T, dtype=float)
    points = np.asarray(points, dtype=float)

    ones = np.ones(points.shape[:-1] + (1, ))
    p = np.concatenate([points, ones], axis=-1)  # so it become [x, y, z , 1]
    p_prime = p @ T_arr.T
    return p_prime[..., :3]