#!/usr/bin/env python3
"""Module that performs PCA on a dataset down to a chosen size."""
import numpy as np


def pca(X, ndim):
    """Return T, the version of X transformed to ndim dimensions."""

    # Job 1: centre the data (NEW: this time X is not centred yet)
    # Hint: subtract the mean of each column, look at line 16 of 0-main.py
    X -= np.mean(X, axis=0)
    # Job 2: SVD of the centred data -> U, s, Vt
    # Hint: X has 2500 rows, add full_matrices=False so U stays small
    U, s, Vt = np.linalg.svd(X, full_matrices=False)

    # Job 3: W = first ndim directions as columns -> shape (d, ndim)
    # Hint: like Job 4 of task 0, but ndim is given, so no cumsum
    W = Vt[:ndim].T

    # Job 4: T = centred data projected on W -> shape (n, ndim)
    # Hint: look at line 18 of 0-main.py
    T = X @ W
    return T
