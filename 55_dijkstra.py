"""Dijkstra's Shortest Path Algorithm
Source: DSA_Questions.pdf
"""

from __future__ import annotations

import heapq
from typing import Dict, List, Tuple

def dijkstra(graph: Dict[int, List[Tuple[int, int]]], start: int, n: int) -> List[float]:
    dist = [float("inf")] * n
    dist[start] = 0
    pq: List[Tuple[float, int]] = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in graph.get(u, []):
            if w < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

if __name__ == "__main__":
    g = {0:[(1,4),(2,1)],1:[(3,1)],2:[(1,2),(3,5)],3:[]}
    print(dijkstra(g, 0, 4))
