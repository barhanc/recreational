from typing import Any


def dfs(G: dict[Any, set[Any]]):
    time = 0
    seen = {u: False for u in G}

    def visit(u: Any):
        nonlocal time
        seen[u] = True
        for v in G[u]:
            if not seen[v]:
                visit(v)
        time += 1  # Time of vertex `u` being processed
        # For toposort add: `order.append(u)`

    for u in G:
        if not seen[u]:
            visit(u)
