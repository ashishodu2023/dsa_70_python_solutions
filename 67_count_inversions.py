"""Count Inversions in an Array
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List, Tuple

def count_inversions(arr: List[int]) -> int:
    def sort_count(a: List[int]) -> Tuple[List[int], int]:
        if len(a) <= 1:
            return a, 0
        mid = len(a)//2
        left, inv_l = sort_count(a[:mid])
        right, inv_r = sort_count(a[mid:])
        merged = []
        i = j = 0
        inv = inv_l + inv_r
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
                inv += len(left) - i
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inv
    _, inv = sort_count(arr)
    return inv

if __name__ == "__main__":
    print(count_inversions([8,4,2,1]))
