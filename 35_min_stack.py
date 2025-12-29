"""Min Stack
Source: DSA_Questions.pdf
"""

from __future__ import annotations

class MinStack:
    def __init__(self) -> None:
        self.stack = []
        self.mins = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.mins or val <= self.mins[-1]:
            self.mins.append(val)

    def pop(self) -> int:
        v = self.stack.pop()
        if v == self.mins[-1]:
            self.mins.pop()
        return v

    def top(self) -> int:
        return self.stack[-1]

    def get_min(self) -> int:
        return self.mins[-1]

if __name__ == "__main__":
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    print(s.get_min())
    s.pop()
    print(s.top(), s.get_min())
