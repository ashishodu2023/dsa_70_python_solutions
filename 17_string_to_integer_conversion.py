"""String to Integer Conversion
Source: DSA_Questions.pdf
"""

from __future__ import annotations

def string_to_int(s: str) -> int:
    s = s.strip()
    if not s:
        raise ValueError("empty string")
    sign = 1
    i = 0
    if s[0] in "+-":
        sign = -1 if s[0] == "-" else 1
        i = 1
    if i == len(s) or not s[i].isdigit():
        raise ValueError(f"invalid integer: {s!r}")
    val = 0
    while i < len(s) and s[i].isdigit():
        val = val * 10 + (ord(s[i]) - ord('0'))
        i += 1
    return sign * val

if __name__ == "__main__":
    print(string_to_int("-123"))
