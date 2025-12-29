"""Kth Smallest Element
Source: DSA_Questions.pdf
"""

from __future__ import annotations

import heapq
from typing import List

def kth_smallest(arr: List[int], k: int) -> int:
    if k <= 0 or k > len(arr):
        raise ValueError("k out of range")
    return heapq.nsmallest(k, arr)[-1]

if __name__ == "__main__":
    print(kth_smallest([7,10,4,3,20,15], 3))
