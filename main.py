#!/usr/bin/env python3
"""
Algorithm Performance Analyzer — entrypoint.

Runs benchmarks, prints an educational summary to the terminal, and
writes Matplotlib figures to ./output/.
"""

from __future__ import annotations

import argparse
import math
import sys

from benchmark import run_all
from visualization import generate_all_plots, use_non_interactive_backend


def _fmt_seconds(s: float) -> str:
    if s < 1e-6:
        return f"{s * 1e9:.2f} ns"
    if s < 1e-3:
        return f"{s * 1e6:.2f} us"
    if s < 1:
        return f"{s * 1e3:.3f} ms"
    return f"{s:.4f} s"


def _rank_by_last_size(
    table: dict[str, dict[int, float]],
    sizes: tuple[int, ...],
) -> tuple[list[tuple[str, float]], int]:
    n = sizes[-1]
    pairs = [(name, by[n]) for name, by in table.items()]
    pairs.sort(key=lambda x: x[1])
    return pairs, n


def _print_table(title: str, table: dict[str, dict[int, float]], sizes: tuple[int, ...]) -> None:
    print(f"\n{'=' * 60}\n  {title}\n{'=' * 60}")
    header = f"{'Algorithm':<18}" + "".join(f"{s:>12}" for s in sizes)
    print(header)
    print("-" * len(header))
    for name in sorted(table.keys()):
        row = f"{name:<18}"
        for s in sizes:
            row += f"{_fmt_seconds(table[name][s]):>12}"
        print(row)


def print_summary(results) -> None:
    """Fastest/slowest and ratios at largest n; scaling commentary."""
    sizes = results.sorting["Bubble Sort"].keys()
    sizes_t = tuple(sorted(sizes))

    _print_table("Sorting - time per dataset size (seconds)", results.sorting, sizes_t)
    _print_table("Search - sorted array, target = last element", results.search, sizes_t)

    sort_rank, n_sort = _rank_by_last_size(results.sorting, sizes_t)
    search_rank, n_search = _rank_by_last_size(results.search, sizes_t)

    fastest_s = sort_rank[0][0]
    slowest_s = sort_rank[-1][0]
    t_fast = sort_rank[0][1]
    t_slow = sort_rank[-1][1]
    ratio_sort = t_slow / t_fast if t_fast > 0 else math.inf

    fastest_f = search_rank[0][0]
    slowest_f = search_rank[-1][0]
    tf = search_rank[0][1]
    ts = search_rank[-1][1]
    ratio_search = ts / tf if tf > 0 else math.inf

    print(f"\n{'=' * 60}\n  Summary (largest tested size)\n{'=' * 60}")
    print(f"\n  Sorting (n = {n_sort}):")
    print(f"    Fastest : {fastest_s}  ({_fmt_seconds(t_fast)})")
    print(f"    Slowest : {slowest_s}  ({_fmt_seconds(t_slow)})")
    print(f"    Slow/fast ratio: {ratio_sort:,.1f}x")

    print(f"\n  Search (n = {n_search}, sorted data, target at end of array):")
    print(f"    Fastest : {fastest_f}  ({_fmt_seconds(tf)})")
    print(f"    Slowest : {slowest_f}  ({_fmt_seconds(ts)})")
    print(
        f"    Slow/fast ratio: {ratio_search:,.1f}x  "
        "(often modest at these n; repeat with larger n to see log vs linear)"
    )

    # Growth heuristic: compare n=100 vs n=10000 factors
    n_small, n_large = sizes_t[0], sizes_t[-1]
    print(f"\n  Scaling snapshot (Sorting, {n_small} -> {n_large} elements):")
    for name, by in sorted(results.sorting.items()):
        t0, t1 = by[n_small], by[n_large]
        fold = t1 / t0 if t0 > 0 else math.inf
        print(f"    {name:<14} time grew ~{fold:,.0f}x (size ratio {n_large // n_small}x)")

    print("\n  Insights:")
    print("    - O(n log n) sorts (merge/quick) stay much closer to each other")
    print("      than to bubble sort as n grows.")
    print("    - Bubble sort's curve explodes because work grows ~n^2.")
    print("    - Search times here are tiny; binary wins more clearly as n -> 1e6+.")

    print(f"\n{'=' * 60}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Benchmark classic CS algorithms.")
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Base seed for dataset generation (default: 42)",
    )
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="Skip saving Matplotlib figures",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory for PNG plots (default: output)",
    )
    args = parser.parse_args(argv)

    use_non_interactive_backend()

    print("\n  Algorithm Performance Analyzer")
    print("  Measuring with time.perf_counter(); bubble sort at n=10,000 may take a moment.\n")

    results = run_all(base_seed=args.seed)
    print_summary(results)

    if not args.no_plots:
        paths = generate_all_plots(results, output_dir=args.output_dir)
        print("  Figures saved:")
        for key, p in paths.items():
            print(f"    - {key}: {p.resolve()}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
