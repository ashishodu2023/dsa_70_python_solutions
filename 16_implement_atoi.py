"""Implement ATOI
Source: DSA_Questions.pdf
"""

from __future__ import annotations

def my_atoi(s: str) -> int:
    s = s.lstrip()
    if not s:
        return 0

    sign = 1
    i = 0
    if s[0] in "+-":
        sign = -1 if s[0] == "-" else 1
        i = 1

    num = 0
    while i < len(s) and s[i].isdigit():
        num = num * 10 + (ord(s[i]) - ord('0'))
        i += 1

    num *= sign
    INT_MIN = -2**31
    INT_MAX = 2**31 - 1
    return max(INT_MIN, min(INT_MAX, num))

if __name__ == "__main__":
    print(my_atoi("   -42"))
