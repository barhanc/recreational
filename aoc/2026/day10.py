import heapq as pq

from math import inf
from typing import Callable
from collections import deque, defaultdict

type P = tuple[int, int]
type Grid = dict[P, str]


def input(path: str = "input.txt") -> list[Grid]:
    grids = map(lambda g: g.split("\n"), open(path).read().split("\n\n"))
    return [{(x, y): c for x, l in enumerate(g) for y, c in enumerate(l)} for g in grids]


def move(g: Grid, z: P, dz: P) -> P:
    return (u, v) if g[u := z[0] + dz[0], v := z[1] + dz[1]] != "#" else z


def bfs(g: Grid, s: P) -> dict[P, float]:
    todo = deque([s])
    time = {p: +inf for p in g} | {s: 0}

    while todo:
        u = todo.popleft()

        for du in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            if time[v := move(g, u, du)] == inf:
                todo.append(v)
                time[v] = time[u] + 1

    return time


def astar(g: Grid, s: frozenset[P], t: frozenset[P]) -> float:
    d = {p: bfs(g, p) for p in t}
    h: Callable[[frozenset[P]], float]
    h = lambda n: max(min(d[p_t][p_n] for p_t in t) for p_n in n)

    time = defaultdict(lambda: +inf)
    time[s] = 0

    todo = [(h(s), 0, s)]

    while todo:
        _, steps, u = pq.heappop(todo)

        if time[u] < steps:
            continue
        if u == t:
            return time[t]

        for dz in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            if time[v := frozenset(move(g, z, dz) for z in u)] > time[u] + 1:
                time[v] = time[u] + 1
                pq.heappush(todo, (h(v) + time[v], time[v], v))  # type: ignore

    return +inf


def task1(grids: list[Grid]) -> int:
    prod = 1
    for g in grids:
        time = {s: bfs(g, s) for s, cell in g.items() if cell == "@"}
        prod *= sum(min(time[s][t] for s in time) for t, cell in g.items() if cell == "S")
    return prod  # type: ignore


def task2(grids: list[Grid]) -> int:
    prod = 1
    for g in grids:
        s = frozenset(p for p, v in g.items() if v == "@")
        t = frozenset(p for p, v in g.items() if v == "S")
        prod *= astar(g, s, t)
    return prod  # type: ignore


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
