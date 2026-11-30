import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code hereư
    indicies = np.arange(N)
    if shuffle:
        indicies = np.random.default_rng(seed).permutation(indicies)
    folds = np.array_split(indicies, k)
    result = []
    for i, val in enumerate(folds):
        training = np.concatenate(folds[:i] + folds[i + 1:])
        result.append({
            "train_idx": training,
            "val_idx": folds[i]
        })
    return result