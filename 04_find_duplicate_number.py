"""Find the Duplicate Number
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def find_duplicate(nums: List[int]) -> int:
    """Floyd's cycle detection; nums contains n+1 integers in [1..n]."""
    slow = nums[0]
    fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow

if __name__ == "__main__":
    print(find_duplicate([1,3,4,2,2]))
