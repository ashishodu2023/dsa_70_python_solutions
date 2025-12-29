"""Subarray with Given Sum
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List, Tuple

def subarray_with_sum(arr: List[int], target: int) -> Tuple[int, int]:
    """Returns (start,end) indices (0-based) for a subarray summing to target. Assumes non-negative ints."""
    start = 0
    cur = 0
    for end, x in enumerate(arr):
        cur += x
        while cur > target and start <= end:
            cur -= arr[start]
            start += 1
        if cur == target:
            return start, end
    return -1, -1

if __name__ == "__main__":
    print(subarray_with_sum([1,2,3,7,5], 12))
