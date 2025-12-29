"""Merge Intervals
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    if not intervals:
        return []
    intervals = sorted([i[:] for i in intervals], key=lambda x: x[0])
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        if s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged

if __name__ == "__main__":
    print(merge_intervals([[1,3],[2,6],[8,10],[15,18]]))
