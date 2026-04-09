"""
Linear and binary search for sorted sequences.

Binary search requires sorted order. The benchmark uses the same sorted
array for both algorithms and searches for a value guaranteed to exist
(last element) so we compare structure growth, not early-exit luck.
"""

from __future__ import annotations


def linear_search(arr: list, target: int) -> int:
    """
    Linear Search — O(n) time, O(1) space.

    Scans from left to right until the target is found or the list ends.
    Works on unsorted data; on sorted data it does not exploit ordering.
    Returns the index of target, or -1 if not found.
    """
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1


def binary_search(arr: list, target: int) -> int:
    """
    Binary Search — O(log n) time, O(1) space.

    Repeatedly halves the search interval using the sorted order property.
    Requires a sorted list. Returns the index of target, or -1 if absent.

    Implemented iteratively to avoid Python recursion overhead in timings.
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


SEARCH_REGISTRY: dict[str, callable] = {
    "Linear Search": linear_search,
    "Binary Search": binary_search,
}
