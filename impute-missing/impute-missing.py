import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    if X.size == 0:
        return X
    if strategy == "mean":
        cols_stat = np.nanmean(X, axis=0)
    else:
        cols_stat = np.nanmedian(X, axis=0)
    cols_stat = np.where(np.isnan(cols_stat), 0.0, cols_stat)
    return np.where(np.isnan(X), cols_stat, X)