"""Detect Cycle in an Undirected Graph
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import Dict, List

def has_cycle_undirected(graph: Dict[int, List[int]], n: int) -> bool:
    visited = [False] * n

    def dfs(u: int, parent: int) -> bool:
        visited[u] = True
        for v in graph.get(u, []):
            if not visited[v]:
                if dfs(v, u):
                    return True
            elif v != parent:
                return True
        return False

    for i in range(n):
        if not visited[i] and dfs(i, -1):
            return True
    return False

if __name__ == "__main__":
    g = {0:[1,2],1:[0,2],2:[0,1,3],3:[2]}
    print(has_cycle_undirected(g, 4))
