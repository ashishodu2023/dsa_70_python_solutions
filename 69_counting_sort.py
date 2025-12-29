"""Counting Sort
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def counting_sort(arr: List[int]) -> List[int]:
    if not arr:
        return []
    mn = min(arr)
    mx = max(arr)
    cnt = [0] * (mx - mn + 1)
    for x in arr:
        cnt[x - mn] += 1
    out = []
    for i, c in enumerate(cnt):
        out.extend([i + mn] * c)
    return out

if __name__ == "__main__":
    print(counting_sort([4,2,2,8,3,3,1]))
