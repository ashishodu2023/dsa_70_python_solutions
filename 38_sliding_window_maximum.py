"""Sliding Window Maximum
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from collections import deque
from typing import List

def max_sliding_window(nums: List[int], k: int) -> List[int]:
    if k <= 0:
        raise ValueError("k must be positive")
    if not nums:
        return []
    dq = deque()  # stores indices, decreasing values
    out = []
    for i, x in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out

if __name__ == "__main__":
    print(max_sliding_window([1,3,-1,-3,5,3,6,7], 3))
