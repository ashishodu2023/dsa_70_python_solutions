"""Rotate an Array by K Steps
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def rotate_array(nums: List[int], k: int) -> List[int]:
    if not nums:
        return []
    n = len(nums)
    k %= n
    if k == 0:
        return nums[:]
    return nums[-k:] + nums[:-k]

if __name__ == "__main__":
    nums = [1,2,3,4,5,6,7]
    print(rotate_array(nums, 3))
