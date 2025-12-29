"""Implement Stack Using Queues
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from collections import deque

class MyStack:
    def __init__(self) -> None:
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        # rotate to make last pushed be front
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q

if __name__ == "__main__":
    s = MyStack()
    s.push(1); s.push(2)
    print(s.top(), s.pop(), s.empty())
