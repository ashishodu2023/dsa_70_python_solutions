"""Minimum Window Substring
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from collections import Counter

def min_window(s: str, t: str) -> str:
    if not s or not t:
        return ""
    need = Counter(t)
    missing = len(t)
    left = 0
    best = (float("inf"), 0, 0)

    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1

        while missing == 0:
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right)
            c = s[left]
            need[c] += 1
            if need[c] > 0:
                missing += 1
            left += 1

    return "" if best[0] == float("inf") else s[best[1]:best[2] + 1]

if __name__ == "__main__":
    print(min_window("ADOBECODEBANC", "ABC"))
