"""Construct Binary Tree from Preorder and Inorder Traversal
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

from typing import List, Dict

def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    idx = {v:i for i,v in enumerate(inorder)}
    pre_i = 0
    def helper(lo: int, hi: int) -> Optional[TreeNode]:
        nonlocal pre_i
        if lo > hi:
            return None
        root_val = preorder[pre_i]
        pre_i += 1
        mid = idx[root_val]
        root = TreeNode(root_val)
        root.left = helper(lo, mid - 1)
        root.right = helper(mid + 1, hi)
        return root
    return helper(0, len(inorder) - 1)

def inorder_list(root: Optional[TreeNode]) -> List[int]:
    return inorder_list(root.left) + [root.val] + inorder_list(root.right) if root else []

if __name__ == "__main__":
    preorder = [3,9,20,15,7]
    inorder = [9,3,15,20,7]
    root = build_tree(preorder, inorder)
    print(inorder_list(root))
