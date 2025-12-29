"""Find the Missing and Repeating Number
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List, Tuple

def find_missing_and_repeating(arr: List[int], n: int) -> Tuple[int, int]:
    freq = {}
    repeating = -1
    for x in arr:
        freq[x] = freq.get(x, 0) + 1
        if freq[x] == 2:
            repeating = x
    missing = -1
    for i in range(1, n + 1):
        if i not in freq:
            missing = i
            break
    return missing, repeating

if __name__ == "__main__":
    print(find_missing_and_repeating([1,3,3,5,4], 5))
