"""Sort a Linked List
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

from typing import Optional, Tuple

def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
        return head

    def split(h: ListNode) -> Tuple[ListNode, ListNode]:
        slow = h
        fast = h.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        return h, mid

    def merge(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        cur = dummy
        while a and b:
            if a.val <= b.val:
                cur.next = a; a = a.next
            else:
                cur.next = b; b = b.next
            cur = cur.next
        cur.next = a if a else b
        return dummy.next

    left, right = split(head)
    return merge(sort_list(left), sort_list(right))

if __name__ == "__main__":
    h = build_list([4,2,1,3])
    print(to_list(sort_list(h)))
