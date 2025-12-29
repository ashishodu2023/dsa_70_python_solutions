"""Next Permutation
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def next_permutation(nums: List[int]) -> List[int]:
    a = nums[:]
    i = len(a) - 2
    while i >= 0 and a[i] >= a[i+1]:
        i -= 1
    if i >= 0:
        j = len(a) - 1
        while a[j] <= a[i]:
            j -= 1
        a[i], a[j] = a[j], a[i]
    a[i+1:] = reversed(a[i+1:])
    return a

if __name__ == "__main__":
    print(next_permutation([1,2,3]))
