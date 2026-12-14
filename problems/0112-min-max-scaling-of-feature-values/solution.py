import numpy as np
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    min = np.min(x)
    max = np.max(x)
    if (min == max):
        return np.zeros(len(x))
    else:
        scaled = []
        for i in range (len(x)):
            scaled.append((x[i] - min) /(max-min))
        return np.array(scaled)
    pass