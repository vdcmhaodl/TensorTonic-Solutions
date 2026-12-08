import numpy as np

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    """
    Returns a dictionary with X_train, X_test, y_train, and y_test.
    """
    # Write code here
    X = np.asarray(X)
    y = np.asarray(y)

    rng = np.random.default_rng(seed)
    train_idx = []
    test_idx = []
    for cls in np.unique(y):
        indices = np.where(y == cls)[0]
        print(indices)
        rng.shuffle(indices)

        n_test = max(1, int(round(len(indices) * test_size)))
        test_idx.extend(indices[:n_test])
        train_idx.extend(indices[n_test:])
    train_idx = sorted(train_idx)
    test_idx = sorted(test_idx)
    return {
        "X_train": X[train_idx],
        "X_test": X[test_idx],
        "y_train": y[train_idx],
        "y_test": y[test_idx]
    }