"""Maximum Product Subarray
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def max_product_subarray(nums: List[int]) -> int:
    if not nums:
        raise ValueError("nums must be non-empty")
    max_prod = min_prod = ans = nums[0]
    for x in nums[1:]:
        if x < 0:
            max_prod, min_prod = min_prod, max_prod
        max_prod = max(x, max_prod * x)
        min_prod = min(x, min_prod * x)
        ans = max(ans, max_prod)
    return ans

if __name__ == "__main__":
    print(max_product_subarray([2,3,-2,4]))
