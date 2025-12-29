"""Breadth-First Search (BFS)
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Any

def bfs(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    visited = set([start])
    q = deque([start])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):
            if v not in visited:
                visited.add(v)
                q.append(v)
    return order

if __name__ == "__main__":
    g = {0:[1,2],1:[2],2:[0,3],3:[3]}
    print(bfs(g, 2))
