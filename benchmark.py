"""
Run timed benchmarks for sorting and search algorithms.

Uses time.perf_counter() for sub-millisecond resolution. Each sorting
run uses a fresh copy of the data. Search runs use a sorted copy plus a
target known to exist (last element) for a fair asymptotic comparison.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

import numpy as np

from dataset_generator import DEFAULT_SIZES, generate_all_sizes
from search_algorithms import SEARCH_REGISTRY
from sorting_algorithms import SORTING_REGISTRY


@dataclass
class BenchmarkResults:
    """Collected timings in seconds: category -> algorithm -> size -> time."""

    sorting: dict[str, dict[int, float]] = field(default_factory=dict)
    search: dict[str, dict[int, float]] = field(default_factory=dict)
    sizes: tuple[int, ...] = DEFAULT_SIZES


def _time_callable(fn, *args, **kwargs) -> float:
    """Return elapsed seconds for one call."""
    t0 = time.perf_counter()
    fn(*args, **kwargs)
    return time.perf_counter() - t0


def run_sorting_benchmark(
    datasets: dict[int, np.ndarray],
    registry: dict[str, callable] | None = None,
) -> dict[str, dict[int, float]]:
    registry = registry or SORTING_REGISTRY
    results: dict[str, dict[int, float]] = {name: {} for name in registry}

    for size, data in sorted(datasets.items()):
        base = data.tolist()
        for name, sort_fn in registry.items():
            work = base.copy()
            elapsed = _time_callable(sort_fn, work)
            # Verify sorted order (cheap sanity check)
            if work != sorted(base):
                raise RuntimeError(f"{name} did not produce sorted order at n={size}")
            results[name][size] = elapsed

    return results


def run_search_benchmark(
    datasets: dict[int, np.ndarray],
    registry: dict[str, callable] | None = None,
) -> dict[str, dict[int, float]]:
    registry = registry or SEARCH_REGISTRY
    results: dict[str, dict[int, float]] = {name: {} for name in registry}

    for size, data in sorted(datasets.items()):
        sorted_list = sorted(data.tolist())
        target = sorted_list[-1]

        for name, search_fn in registry.items():
            # Fresh timing per algorithm (array unchanged by search)
            def run_search() -> None:
                idx = search_fn(sorted_list, target)
                if idx < 0:
                    raise RuntimeError(f"{name} missed existing target at n={size}")

            elapsed = _time_callable(run_search)
            results[name][size] = elapsed

    return results


def run_all(
    sizes: tuple[int, ...] = DEFAULT_SIZES,
    base_seed: int = 42,
) -> BenchmarkResults:
    datasets = generate_all_sizes(sizes=sizes, base_seed=base_seed)
    return BenchmarkResults(
        sorting=run_sorting_benchmark(datasets),
        search=run_search_benchmark(datasets),
        sizes=sizes,
    )
