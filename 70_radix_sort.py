"""Radix Sort
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def radix_sort(arr: List[int]) -> List[int]:
    if not arr:
        return []
    if any(x < 0 for x in arr):
        raise ValueError("radix_sort in this file supports non-negative integers only")

    a = arr[:]
    exp = 1
    mx = max(a)

    while mx // exp > 0:
        a = _counting_sort_by_digit(a, exp)
        exp *= 10

    return a

def _counting_sort_by_digit(a: List[int], exp: int) -> List[int]:
    n = len(a)
    out = [0] * n
    cnt = [0] * 10
    for x in a:
        digit = (x // exp) % 10
        cnt[digit] += 1
    for i in range(1, 10):
        cnt[i] += cnt[i - 1]
    for i in range(n - 1, -1, -1):
        digit = (a[i] // exp) % 10
        out[cnt[digit] - 1] = a[i]
        cnt[digit] -= 1
    return out

if __name__ == "__main__":
    print(radix_sort([170,45,75,90,802,24,2,66]))
