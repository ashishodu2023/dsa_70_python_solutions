"""Reverse Words in a String
Source: DSA_Questions.pdf
"""

from __future__ import annotations

def reverse_words(s: str) -> str:
    return " ".join(s.split()[::-1])

if __name__ == "__main__":
    print(reverse_words("the sky is blue"))
