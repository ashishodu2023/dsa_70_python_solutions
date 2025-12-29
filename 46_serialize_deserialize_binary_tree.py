"""Serialize and Deserialize a Binary Tree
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

def serialize(root: Optional[TreeNode]) -> str:
    out = []
    def helper(node: Optional[TreeNode]) -> None:
        if not node:
            out.append("null")
            return
        out.append(str(node.val))
        helper(node.left)
        helper(node.right)
    helper(root)
    return ",".join(out)

def deserialize(data: str) -> Optional[TreeNode]:
    it = iter(data.split(","))
    def helper() -> Optional[TreeNode]:
        v = next(it)
        if v == "null":
            return None
        node = TreeNode(int(v))
        node.left = helper()
        node.right = helper()
        return node
    return helper()

if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    s = serialize(root)
    r = deserialize(s)
    print(s, r.val if r else None)
