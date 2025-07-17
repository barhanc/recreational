import heapq

from math import inf
from typing import Any
from random import choice


def prim(G: dict[Any, dict[Any, int]]) -> int:
    """
    This solution is O(E log V) which is more efficient if the graph is sparse. Note however that
    the maximum number of vertices in `todo` priority queue can be on the order of O(E) and we
    remove multiple times the already processed vertex (this is what the condition `c != cost[u]` is
    for).
    """
    todo = []
    cost = {u: +inf for u in G}

    total_cost = 0
    s = choice(list(G.keys()))

    cost[s] = 0
    heapq.heappush(todo, (cost[s], s))

    while todo:
        c, u = heapq.heappop(todo)
        if c != cost[u]:
            continue

        total_cost += c

        for v in G[u]:
            if (alt := G[u][v]) < cost[v]:
                cost[v] = alt
                heapq.heappush(todo, (cost[v], v))

    return total_cost


def prim(G: dict[Any, dict[Any, int]]) -> int:
    """
    This solution is O(V**2) which is more efficient if the graph is dense. Let's note here that it
    is impossible to add a vertex `v` to the set `todo` after it has already been removed from
    `todo` as the vertex with minimum cost. This is because after removal, the `cost[v]` value is
    optimal and afterwards the condition `alt < cost[v]` is always `False`.
    """
    todo = set()
    cost = {u: +inf for u in G}

    total_cost = 0
    s = choice(list(G.keys()))

    cost[s] = 0
    todo.add(s)

    while todo:
        u = min(todo, key=lambda v: cost[v])
        todo.remove(u)

        total_cost += cost[u]

        for v in G[u]:
            if (alt := G[u][v]) < cost[v]:
                cost[v] = alt
                todo.add(v)

    return total_cost
