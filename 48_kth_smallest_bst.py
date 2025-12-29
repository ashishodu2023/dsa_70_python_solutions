"""Kth Smallest Element in a BST
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, List, Deque
from collections import deque

@dataclass
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None

def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack = []
    cur = root
    while True:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right

if __name__ == "__main__":
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    print(kth_smallest(root, 2))
