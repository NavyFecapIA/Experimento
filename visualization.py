"""
Plot benchmark results with Matplotlib.

Saves PNG figures under output/ by default. Uses a log scale on the
time axis when spread is large (typical when bubble sort meets n=10_000).
"""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib.pyplot as plt

from benchmark import BenchmarkResults


def _autoscale_times(ax, series_list: list[list[float]]) -> None:
    flat = [t for series in series_list for t in series if t > 0]
    if not flat:
        return
    ratio = max(flat) / min(flat)
    if ratio > 50:
        ax.set_yscale("log")


def plot_sorting_results(
    results: BenchmarkResults,
    output_dir: str | Path = "output",
    filename: str = "sorting_performance.png",
) -> Path:
    """Line chart: dataset size vs time for each sorting algorithm."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    path = Path(output_dir) / filename

    sizes = list(results.sizes)
    fig, ax = plt.subplots(figsize=(9, 5.5))

    series_times: list[list[float]] = []
    for name, by_size in results.sorting.items():
        times = [by_size[s] for s in sizes]
        series_times.append(times)
        ax.plot(sizes, times, marker="o", linewidth=2, label=name)

    ax.set_xlabel("Dataset size (n)")
    ax.set_ylabel("Time (seconds)")
    ax.set_title("Sorting: execution time vs dataset size")
    ax.legend()
    ax.grid(True, alpha=0.3)
    _autoscale_times(ax, series_times)

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_search_results(
    results: BenchmarkResults,
    output_dir: str | Path = "output",
    filename: str = "search_performance.png",
) -> Path:
    """Line chart for linear vs binary search."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    path = Path(output_dir) / filename

    sizes = list(results.sizes)
    fig, ax = plt.subplots(figsize=(9, 5.5))

    series_times: list[list[float]] = []
    for name, by_size in results.search.items():
        times = [by_size[s] for s in sizes]
        series_times.append(times)
        ax.plot(sizes, times, marker="s", linewidth=2, label=name)

    ax.set_xlabel("Dataset size (n) — sorted array, target = last element")
    ax.set_ylabel("Time (seconds)")
    ax.set_title("Search: execution time vs dataset size")
    ax.legend()
    ax.grid(True, alpha=0.3)
    _autoscale_times(ax, series_times)

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_combined_overview(
    results: BenchmarkResults,
    output_dir: str | Path = "output",
    filename: str = "all_algorithms_overview.png",
) -> Path:
    """
    Two subplots (sorting vs search) for a single-page comparison.

    Helps beginners see different magnitude scales: sorting dominates cost;
    search stays tiny unless n is huge.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    path = Path(output_dir) / filename
    sizes = list(results.sizes)

    fig, (ax_sort, ax_find) = plt.subplots(1, 2, figsize=(12, 5))

    sort_series: list[list[float]] = []
    for name, by_size in results.sorting.items():
        times = [by_size[s] for s in sizes]
        sort_series.append(times)
        ax_sort.plot(sizes, times, marker="o", label=name)
    ax_sort.set_title("Sorting algorithms")
    ax_sort.set_xlabel("n")
    ax_sort.set_ylabel("Time (s)")
    ax_sort.legend(fontsize=8)
    ax_sort.grid(True, alpha=0.3)
    _autoscale_times(ax_sort, sort_series)

    search_series: list[list[float]] = []
    for name, by_size in results.search.items():
        times = [by_size[s] for s in sizes]
        search_series.append(times)
        ax_find.plot(sizes, times, marker="s", label=name)
    ax_find.set_title("Search algorithms (sorted data)")
    ax_find.set_xlabel("n")
    ax_find.set_ylabel("Time (s)")
    ax_find.legend(fontsize=8)
    ax_find.grid(True, alpha=0.3)
    _autoscale_times(ax_find, search_series)

    fig.suptitle("Algorithm performance overview", fontsize=14)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def generate_all_plots(
    results: BenchmarkResults,
    output_dir: str | Path = "output",
) -> dict[str, Path]:
    """Create all figures; return map name -> file path."""
    out = Path(output_dir)
    return {
        "sorting": plot_sorting_results(results, out),
        "search": plot_search_results(results, out),
        "overview": plot_combined_overview(results, out),
    }


def use_non_interactive_backend() -> None:
    """Safe default when no display is available (servers, some IDEs)."""
    if os.environ.get("MPLBACKEND"):
        return
    try:
        plt.switch_backend("Agg")
    except Exception:
        pass
