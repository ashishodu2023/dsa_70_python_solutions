"""Find the Intersection Point of Two Linked Lists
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

def get_intersection_node(headA: Optional[ListNode], headB: Optional[ListNode]) -> Optional[ListNode]:
    pA, pB = headA, headB
    while pA is not pB:
        pA = pA.next if pA else headB
        pB = pB.next if pB else headA
    return pA

if __name__ == "__main__":
    # A: 4->1->8->4->5
    # B: 5->0->1->8->4->5 (intersect at 8)
    inter = build_list([8,4,5])
    a = build_list([4,1]); b = build_list([5,0,1])
    # attach
    ta = a
    while ta.next: ta = ta.next
    ta.next = inter
    tb = b
    while tb.next: tb = tb.next
    tb.next = inter
    node = get_intersection_node(a,b)
    print(node.val if node else None)
