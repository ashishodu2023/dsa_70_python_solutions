"""Detect and Remove a Loop in a Linked List
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, List

@dataclass
class ListNode:
    val: int
    next: Optional["ListNode"] = None

def build_list(values: List[int]) -> Optional[ListNode]:
    if not values:
        return None
    head = ListNode(values[0])
    cur = head
    for v in values[1:]:
        cur.next = ListNode(v)
        cur = cur.next
    return head

def to_list(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

from typing import Optional

def detect_and_remove_loop(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
        return head
    slow = fast = head
    # detect
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return head  # no loop

    # find start of loop
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # slow/fast is at loop start; find last node in loop
    ptr = slow
    while ptr.next != slow:
        ptr = ptr.next
    ptr.next = None
    return head

if __name__ == "__main__":
    # create 1->2->3->4->5 and loop back to 3
    h = build_list([1,2,3,4,5])
    third = h.next.next
    tail = third
    while tail.next:
        tail = tail.next
    tail.next = third
    h = detect_and_remove_loop(h)
    print(to_list(h))
