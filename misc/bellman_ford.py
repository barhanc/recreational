from math import inf
from typing import Any


def bellman_ford(G: dict[Any, dict[Any, int]], s: Any) -> dict[Any, int]:
    n = len(G)
    dist = {u: +inf for u in G}
    dist[s] = 0

    for _ in range(n - 1):
        for u in G:
            for v in G[u]:
                if (alt := dist[u] + G[u][v]) < dist[v]:
                    dist[v] = alt

    for u in G:
        for v in G[u]:
            if dist[v] > dist[u] + G[u][v]:
                raise RuntimeError("Negative cycle!")

    return dist
