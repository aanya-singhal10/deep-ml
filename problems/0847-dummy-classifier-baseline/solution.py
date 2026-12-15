import numpy as np
from collections import Counter

def dummy_classifier(y_train, n_test, strategy, constant=None):
    """
    Produce baseline predictions of length n_test using the given strategy.
    Returns a Python list of predicted labels.
    """
    classes, counts = np.unique(y_train, return_counts=True)

    if strategy == "most_frequent":
        most_freq = classes[np.argmax(counts)]
        return [most_freq] * n_test

    elif strategy == "constant":
        return [constant] * n_test

    elif strategy == "uniform":
        predictions = []

        for i in range(n_test):
            predictions.append(classes[i % len(classes)])

        return predictions

    elif strategy == "stratified":

        # Step 1: Calculate class proportions
        frequency = counts / len(y_train)

        # Step 2: Calculate ideal number of predictions
        exact = frequency * n_test

        # Step 3: Take whole-number allocations
        allocation = np.floor(exact).astype(int)

        # Step 4: Calculate remaining predictions
        remaining = n_test - np.sum(allocation)

        # Step 5: Calculate decimal remainders
        remainders = exact - allocation

        # Step 6: Sort by largest remainder
        # Ties are resolved by smallest class label
        order = np.argsort(-remainders, kind="stable")

        # Step 7: Distribute remaining predictions
        for i in order[:remaining]:
            allocation[i] += 1

        # Step 8: Create predictions grouped by class
        predictions = []

        for i in range(len(classes)):
            for j in range(allocation[i]):
                predictions.append(classes[i])

        return predictions

    else:
        raise ValueError("Invalid strategy")
        return list


    pass
