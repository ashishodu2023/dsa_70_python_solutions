"""Maximum Path Sum in a Binary Tree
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

def max_path_sum(root: Optional[TreeNode]) -> int:
    best = -10**18
    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if not node:
            return 0
        lg = max(gain(node.left), 0)
        rg = max(gain(node.right), 0)
        best = max(best, node.val + lg + rg)
        return node.val + max(lg, rg)
    gain(root)
    return best

if __name__ == "__main__":
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(max_path_sum(root))
