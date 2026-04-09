"""
Dataset generation for algorithm benchmarking.

Uses NumPy to produce reproducible pseudo-random integer arrays at
fixed sizes so every run compares the same distribution of inputs
(only the random seed differs unless you change it in main).
"""

from __future__ import annotations

import numpy as np

# Default sizes requested for the educational experiment
DEFAULT_SIZES = (100, 1000, 5000, 10000)


def generate_integer_dataset(size: int, seed: int | None = None) -> np.ndarray:
    """
    Build a 1-D array of random integers in a fixed range.

    Range [-10_000, 10_000] keeps values dense enough that linear search
    still touches many elements when looking for a needle that exists.

    Parameters
    ----------
    size : int
        Number of elements.
    seed : int | None
        If set, passed to np.random.default_rng for reproducibility.

    Returns
    -------
    np.ndarray
        dtype int64, shape (size,).
    """
    rng = np.random.default_rng(seed)
    return rng.integers(low=-10_000, high=10_001, size=size, dtype=np.int64)


def generate_all_sizes(
    sizes: tuple[int, ...] = DEFAULT_SIZES,
    base_seed: int = 42,
) -> dict[int, np.ndarray]:
    """
    Produce one dataset per size using distinct-but-deterministic seeds.

    Each size gets seed base_seed + size so arrays are independent but
    runs are reproducible.
    """
    return {n: generate_integer_dataset(n, seed=base_seed + n) for n in sizes}
