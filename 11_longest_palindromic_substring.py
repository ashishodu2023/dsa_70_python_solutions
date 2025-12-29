"""Longest Palindromic Substring
Source: DSA_Questions.pdf
"""

from __future__ import annotations

def longest_palindrome(s: str) -> str:
    if not s:
        return ""
    best_l = best_r = 0

    def expand(l: int, r: int) -> None:
        nonlocal best_l, best_r
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        l += 1
        r -= 1
        if r - l > best_r - best_l:
            best_l, best_r = l, r

    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)

    return s[best_l:best_r + 1]

if __name__ == "__main__":
    print(longest_palindrome("babad"))
