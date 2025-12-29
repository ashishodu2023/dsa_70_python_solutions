"""Clone a Linked List with Random Pointers
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

@dataclass
class Node:
    val: int
    next: Optional["Node"] = None
    random: Optional["Node"] = None

def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    if not head:
        return None

    # Interleave copied nodes
    cur = head
    while cur:
        copy = Node(cur.val, cur.next, None)
        cur.next = copy
        cur = copy.next

    # Assign random pointers for copies
    cur = head
    while cur:
        if cur.random:
            cur.next.random = cur.random.next
        cur = cur.next.next

    # Separate lists
    cur = head
    copy_head = head.next
    while cur:
        copy = cur.next
        cur.next = copy.next
        copy.next = copy.next.next if copy.next else None
        cur = cur.next

    return copy_head

if __name__ == "__main__":
    a = Node(1); b = Node(2); c = Node(3)
    a.next=b; b.next=c
    a.random=c; b.random=a
    cloned = copy_random_list(a)
    # print cloned sequence and random vals
    cur = cloned
    out = []
    while cur:
        out.append((cur.val, cur.random.val if cur.random else None))
        cur = cur.next
    print(out)
