"""Circular Queue Implementation
Source: DSA_Questions.pdf
"""

from __future__ import annotations

class MyCircularQueue:
    def __init__(self, k: int) -> None:
        if k <= 0:
            raise ValueError("k must be positive")
        self.q = [0] * k
        self.k = k
        self.front = 0
        self.size = 0

    def en_queue(self, value: int) -> bool:
        if self.is_full():
            return False
        rear = (self.front + self.size) % self.k
        self.q[rear] = value
        self.size += 1
        return True

    def de_queue(self) -> bool:
        if self.is_empty():
            return False
        self.front = (self.front + 1) % self.k
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.is_empty() else self.q[self.front]

    def Rear(self) -> int:
        if self.is_empty():
            return -1
        rear = (self.front + self.size - 1) % self.k
        return self.q[rear]

    def is_empty(self) -> bool:
        return self.size == 0

    def is_full(self) -> bool:
        return self.size == self.k

if __name__ == "__main__":
    q = MyCircularQueue(3)
    print(q.en_queue(1), q.en_queue(2), q.Front(), q.Rear())
