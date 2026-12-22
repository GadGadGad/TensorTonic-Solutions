import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    if len(y) == 0:
        return 0.0
    
    y_arr = np.asarray(y, np.float32)
    _, counts = np.unique(y_arr, return_counts=True)
    prob = counts / len(y)
    entropy = - np.sum(prob * np.log2(prob), axis=-1)
    return float(entropy)