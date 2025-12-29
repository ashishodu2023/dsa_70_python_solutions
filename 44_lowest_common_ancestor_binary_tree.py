"""Lowest Common Ancestor in a Binary Tree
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

def lowest_common_ancestor(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    if not root or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right

if __name__ == "__main__":
    # build simple tree and test
    root = TreeNode(3, TreeNode(5), TreeNode(1))
    p = root.left
    q = root.right
    ans = lowest_common_ancestor(root, p, q)
    print(ans.val if ans else None)
