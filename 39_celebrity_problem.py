"""Celebrity Problem
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def find_celebrity(matrix: List[List[int]]) -> int:
    n = len(matrix)
    if n == 0:
        return -1
    cand = 0
    for i in range(1, n):
        if matrix[cand][i] == 1:
            cand = i
    for i in range(n):
        if i == cand:
            continue
        if matrix[cand][i] == 1 or matrix[i][cand] == 0:
            return -1
    return cand

if __name__ == "__main__":
    m = [[0,1,0],[0,0,0],[0,1,0]]
    print(find_celebrity(m))
