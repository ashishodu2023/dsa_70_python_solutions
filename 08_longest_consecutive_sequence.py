"""Longest Consecutive Sequence
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def longest_consecutive(nums: List[int]) -> int:
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:
            y = x
            while y in s:
                y += 1
            best = max(best, y - x)
    return best

if __name__ == "__main__":
    print(longest_consecutive([100,4,200,1,3,2]))
