from math import inf
from collections import deque, defaultdict

type Graph = dict[int, set[int]]


def input(path: str = "input.txt") -> Graph:
    g = defaultdict(set)
    for line in open(path):
        u, vs = line.split("-")
        for v in map(int, vs.split(",")):
            g[int(u)].add(v)
            g[v].add(int(u))
    return g


def bfs(graph: Graph, s: int) -> dict[int, int]:
    seen = {s}
    todo = deque([s])
    dist = {u: +inf for u in graph} | {s: 0}

    while todo:
        u = todo.popleft()
        for v in graph[u]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
                dist[v] = dist[u] + 1

    return dist  # type: ignore


def task1(graph: Graph) -> int:
    corners = [u for u in graph if len(graph[u]) == 2]
    dist = {c: bfs(graph, c) for c in corners}

    for u in graph:
        if all(dist[c][u] == dist[corners[0]][u] for c in corners):
            return u

    return -1


def task2(graph: Graph, target: int = 2026) -> tuple[int, int]:
    lattice = ((-1, -1), (-1, +1), (+1, -1), (+1, +1))
    simplex = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    circles = {u: set() for u in simplex}

    n = {v: bfs(graph, v)[target] for v in simplex}

    for v, (x, y) in simplex.items():
        for k in range(n[v] + 1):
            circles[v] |= {(x + dx * k, y + dy * (n[v] - k)) for dx, dy in lattice}

    return set.intersection(*circles.values()).pop()


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
