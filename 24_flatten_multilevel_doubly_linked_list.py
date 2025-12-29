"""Flatten a Multilevel Doubly Linked List
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

@dataclass
class Node:
    val: int
    prev: Optional["Node"] = None
    next: Optional["Node"] = None
    child: Optional["Node"] = None

def flatten(head: Optional[Node]) -> Optional[Node]:
    if not head:
        return head
    stack = []
    cur = head
    while cur:
        if cur.child:
            if cur.next:
                stack.append(cur.next)
                cur.next.prev = None
            cur.next = cur.child
            cur.child.prev = cur
            cur.child = None
        if not cur.next and stack:
            nxt = stack.pop()
            cur.next = nxt
            nxt.prev = cur
        cur = cur.next
    return head

if __name__ == "__main__":
    # Minimal smoke test: 1-2 with 2 child 3
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n1.next = n2; n2.prev = n1
    n2.child = n3
    head = flatten(n1)
    out = []
    cur = head
    while cur:
        out.append(cur.val)
        cur = cur.next
    print(out)
