import numpy as np

def to_categorical(x, n_col = None):
    # Your code here
    if n_col is None:
        n_col = np.max(x) + 1

    encoded = np.zeros((len(x), n_col), dtype=int)

    for i in range(len(x)):
        encoded[i, x[i]] = 1

    return encoded
    pass