import heapq

from math import inf
from typing import Any


def dijkstra(G: dict[Any, dict[Any, int]], s: Any) -> dict[Any, int]:
    """
    This solution is O(E log V) which is more efficient if the graph is sparse. Note however that
    the maximum number of vertices in `todo` priority queue can be on the order of O(E) and we
    remove multiple times the already processed vertex (this is what the condition `d != dist[u]` is
    for).

    NOTE: Tricks:
        * For multisource Dijkstra you just need to set dist[s] = 0 for all sources and add them to
          the PQ. This is equivalent to adding a super-source which connects to all of the sources
          with 0-weight edges.
        
        * If the weights have only values 0 or 1, you can solve the problem in O(E + V) by using
          deque instead of a priority queue and append the vertex to the end if `w = 1` or at the
          beginning if `w = 0`.
    """
    assert s in G

    todo = []
    dist = {u: +inf for u in G}

    dist[s] = 0
    heapq.heappush(todo, (dist[s], s))

    while todo:
        d, u = heapq.heappop(todo)
        if d != dist[u]:
            continue

        for v in G[u]:
            if (alt := dist[u] + G[u][v]) < dist[v]:
                dist[v] = alt
                heapq.heappush((dist[v], v))

    return dist


def dijkstra(G: dict[Any, dict[Any, int]], s: Any) -> dict[Any, int]:
    """
    This solution is O(V**2) which is more efficient if the graph is dense. Let's note here that it
    is impossible to add a vertex `v` to the set `todo` after it has already been removed from
    `todo` as the vertex with minimum distance. This is because after removal, the `dist[v]` value
    is optimal and afterwards the condition `alt < cost[v]` is always `False`.
    """
    assert s in G

    todo = set()
    dist = {u: +inf for u in G}

    dist[s] = 0
    todo.add(s)

    while todo:
        u = min(todo, key=lambda v: dist[v])
        todo.remove(u)

        for v in G[u]:
            if (alt := dist[u] + G[u][v]) < dist[v]:
                dist[v] = alt
                todo.add(v)

    return dist
