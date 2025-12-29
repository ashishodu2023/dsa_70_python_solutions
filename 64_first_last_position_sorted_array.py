"""Find First and Last Position of Element
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List, Tuple

def search_range(nums: List[int], target: int) -> Tuple[int, int]:
    def lower_bound() -> int:
        l, r = 0, len(nums)
        while l < r:
            m = (l + r) // 2
            if nums[m] < target:
                l = m + 1
            else:
                r = m
        return l

    def upper_bound() -> int:
        l, r = 0, len(nums)
        while l < r:
            m = (l + r) // 2
            if nums[m] <= target:
                l = m + 1
            else:
                r = m
        return l

    l = lower_bound()
    r = upper_bound() - 1
    if l <= r and l < len(nums) and nums[l] == target:
        return l, r
    return -1, -1

if __name__ == "__main__":
    print(search_range([5,7,7,8,8,10], 8))
