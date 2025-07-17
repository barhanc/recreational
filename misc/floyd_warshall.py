from math import inf
from typing import Any


def floyd_warshall(G: dict[Any, dict[Any, int]]) -> dict[Any, dict[Any, int]]:
    dist = {u: {v: +inf for v in G} for u in G}
    for u in G:
        for v in G[u]:
            dist[u][v] = G[u][v]

    for k in G:
        for u in G:
            for v in G:
                dist[u][v] = min(dist[u][v], dist[u][k] + dist[k][v])

    return dist
