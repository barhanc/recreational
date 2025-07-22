from math import inf
from typing import Any
from collections import deque


def bfs(G: dict[Any, set[Any]], s: Any) -> dict[Any, int]:
    """
    NOTE: For multi-source BFS you just need to set dist[s] = 0 for all sources and add them to the
    queue. This is equivalent to adding a super-source which connects to all of the sources with
    0-weight edges.
    """
    todo = deque()
    dist = {u: +inf for u in G}
    seen = {u: False for u in G}

    todo.append(s)
    dist[s] = 0
    seen[s] = True

    while todo:
        u = todo.popleft()
        for v in G[u]:
            if not seen[v]:
                seen[v] = True
                dist[v] = dist[u] + 1
                todo.append(v)

    return dist


if __name__ == "__main__":
    G = {0: {1, 2}, 1: {0, 2, 3}, 2: {0, 1, 4}, 3: {1, 4}, 4: {2, 3}}
    assert bfs(G, s=0) == {0: 0, 1: 1, 2: 1, 3: 2, 4: 2}
    assert bfs(G, s=3) == {3: 0, 4: 1, 1: 1, 2: 2, 0: 2}
