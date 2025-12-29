"""Detect Cycle in a Directed Graph
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import Dict, List

def has_cycle_directed(graph: Dict[int, List[int]], n: int) -> bool:
    visited = [False] * n
    in_stack = [False] * n

    def dfs(u: int) -> bool:
        visited[u] = True
        in_stack[u] = True
        for v in graph.get(u, []):
            if not visited[v]:
                if dfs(v):
                    return True
            elif in_stack[v]:
                return True
        in_stack[u] = False
        return False

    for i in range(n):
        if not visited[i] and dfs(i):
            return True
    return False

if __name__ == "__main__":
    g = {0:[1],1:[2],2:[0]}
    print(has_cycle_directed(g, 3))
