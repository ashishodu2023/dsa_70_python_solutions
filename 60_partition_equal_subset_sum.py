"""Partition Equal Subset Sum
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for s in range(target, x - 1, -1):
            dp[s] = dp[s] or dp[s - x]
    return dp[target]

if __name__ == "__main__":
    print(can_partition([1,5,11,5]))
