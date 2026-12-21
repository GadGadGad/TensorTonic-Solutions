import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    x_arr = np.asarray(x)
    p_arr = np.asarray(p)

    return np.dot(x_arr, p_arr)