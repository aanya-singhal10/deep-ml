import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    standardized_data = []
    normalized_data = []
    mu = np.mean(data, axis=0)
    sigma = np.std(data, axis=0)
    min = np.min(data, axis=0)
    max = np.max(data, axis=0)
    for i in range (len(data)):
        standardized_data.append(np.round(((data[i] - mu)/sigma), 4))
        normalized_data.append(np.round(((data[i] - min)/(max - min)), 4))
    return np.array(standardized_data), np.array(normalized_data)