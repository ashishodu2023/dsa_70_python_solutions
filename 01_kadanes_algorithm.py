"""Find the Largest Sum Contiguous Subarray (Kadane's Algorithm)
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def max_subarray_sum(arr: List[int]) -> int:
    if not arr:
        raise ValueError("arr must be non-empty")
    best = arr[0]
    cur = arr[0]
    for x in arr[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

if __name__ == "__main__":
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(max_subarray_sum(arr))
