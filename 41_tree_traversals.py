"""Inorder, Preorder, Postorder Traversals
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

def inorder(root: Optional[TreeNode]) -> List[int]:
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []

def preorder(root: Optional[TreeNode]) -> List[int]:
    return [root.val] + preorder(root.left) + preorder(root.right) if root else []

def postorder(root: Optional[TreeNode]) -> List[int]:
    return postorder(root.left) + postorder(root.right) + [root.val] if root else []

if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    print(inorder(root))
    print(preorder(root))
    print(postorder(root))
