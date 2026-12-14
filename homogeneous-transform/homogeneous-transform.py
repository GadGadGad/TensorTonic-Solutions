import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    T_arr = np.asarray(T) # (4, 4)
    points_arr = np.asarray(points) # (3, )

    ones = np.ones(points_arr.shape[:-1] + (1, ))
    p = np.concatenate([points_arr, ones], axis=-1) # (4, )
    p_prime = p @ T_arr.T

    return p_prime[..., :3]

    

    
    
    
        