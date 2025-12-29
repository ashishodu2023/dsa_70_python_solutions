"""Check for Valid Parentheses
Source: DSA_Questions.pdf
"""

from __future__ import annotations

def is_valid_parentheses(s: str) -> bool:
    stack = []
    match = {')':'(', ']':'[', '}':'{'}
    for ch in s:
        if ch in match:
            if not stack or stack.pop() != match[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

if __name__ == "__main__":
    print(is_valid_parentheses("()[]{}"))
