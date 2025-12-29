"""Depth-First Search (DFS)
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import Dict, List, Any, Set

def dfs(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    visited: Set[Any] = set()
    order: List[Any] = []

    def go(u: Any) -> None:
        visited.add(u)
        order.append(u)
        for v in graph.get(u, []):
            if v not in visited:
                go(v)

    go(start)
    return order

if __name__ == "__main__":
    g = {0:[1,2],1:[2],2:[0,3],3:[3]}
    print(dfs(g, 2))
