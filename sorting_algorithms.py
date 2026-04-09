"""
Classic sorting algorithms implemented for education and timing.

Each routine is used on a fresh copy of the data. Bubble sort and quick
sort mutate a list in place; merge sort builds a new list, then we copy
results back via a thin wrapper so benchmarks share the same timing API.
"""

from __future__ import annotations

from collections.abc import Callable


def bubble_sort(arr: list) -> None:
    """
    Bubble Sort — O(n^2) time, O(1) extra space.

    Repeatedly steps through the list, compares adjacent pairs and swaps
    them if they are in the wrong order. The largest unsorted element
    "bubbles" to its place each pass.

    Stable: yes. This is the classic double-loop version (no early exit).
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def _merge(left: list, right: list) -> list:
    """Merge two sorted halves into one sorted list."""
    merged: list = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(arr: list) -> list:
    """
    Merge Sort — O(n log n) time, O(n) extra space.

    Divide-and-conquer: split the list in half, sort each half
    recursively, then merge the two sorted halves. Predictable performance
    regardless of input order; stable and well-suited to merge-heavy data.
    """
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _partition(arr: list, low: int, high: int) -> int:
    """Lomuto partition: pivot is arr[high]. Returns final pivot index."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr: list, low: int | None = None, high: int | None = None) -> None:
    """
    Quick Sort — average O(n log n) time, O(log n) stack; worst O(n^2).

    Choose a pivot, partition so smaller elements are left and larger
    right, then recurse on both sides. Worst case occurs when the pivot
    is always extreme (e.g. sorted input with last-element pivot).
    """
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1
    if low < high:
        pi = _partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


def _merge_sort_inplace_wrapper(arr: list) -> None:
    """Merge sort returns a new list; write result back for uniform API."""
    sorted_arr = merge_sort(arr)
    arr.clear()
    arr.extend(sorted_arr)


SORTING_REGISTRY: dict[str, Callable[[list], None]] = {
    "Bubble Sort": bubble_sort,
    "Merge Sort": _merge_sort_inplace_wrapper,
    "Quick Sort": quick_sort,
}
