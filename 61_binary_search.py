"""Binary Search
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def binary_search(arr: List[int], target: int) -> int:
    l, r = 0, len(arr) - 1
    while l <= r:
        m = (l + r) // 2
        if arr[m] == target:
            return m
        if arr[m] < target:
            l = m + 1
        else:
            r = m - 1
    return -1

if __name__ == "__main__":
    print(binary_search([1,3,5,7,9], 5))
