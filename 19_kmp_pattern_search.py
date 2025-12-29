"""KMP Algorithm for Pattern Searching
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def kmp_search(text: str, pattern: str) -> int:
    if pattern == "":
        return 0

    def build_lps(p: str) -> List[int]:
        lps = [0] * len(p)
        length = 0
        i = 1
        while i < len(p):
            if p[i] == p[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
        return lps

    lps = build_lps(pattern)
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

if __name__ == "__main__":
    print(kmp_search("abxabcabcaby", "abcaby"))
