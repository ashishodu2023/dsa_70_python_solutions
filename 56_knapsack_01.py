"""0/1 Knapsack Problem
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        w, v = weights[i], values[i]
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]

if __name__ == "__main__":
    print(knapsack_01([1,2,3], [60,100,120], 5))
