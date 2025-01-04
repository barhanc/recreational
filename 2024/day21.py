from math import inf
from typing import Literal
from functools import cache
from queue import PriorityQueue
from dataclasses import dataclass
from collections import defaultdict


@dataclass(frozen=True, order=True)
class State:
    code: str
    num: str
    dir: str


@cache
def f(
    i: int,
    b_prev: Literal["<", ">", "^", "v", "A"],
    b_curr: Literal["<", ">", "^", "v", "A"],
) -> int:
    """
    Minimum cost to press button `b_curr` on `i`-th directional keypad given that previously pressed
    button was `b_prev`.
    """
    if i == 0:
        return 1

    paths = {
        "<": {"<": ["A"], ">": [">>A"], "^": [">^A"], "v": [">A"], "A": [">>^A", ">^>A"]},
        ">": {"<": ["<<A"], ">": ["A"], "^": ["<^A", "^<A"], "v": ["<A"], "A": ["^A"]},
        "^": {"<": ["v<A"], ">": ["v>A", ">vA"], "^": ["A"], "v": ["vA"], "A": [">A"]},
        "v": {"<": ["<A"], ">": [">A"], "^": ["^A"], "v": ["A"], "A": ["^>A", ">^A"]},
        "A": {"<": ["v<<A", "<v<A"], ">": ["vA"], "^": ["<A"], "v": ["<vA", "v<A"], "A": ["A"]},
    }

    return min(sum(f(i - 1, a, b) for a, b in zip("A" + path[:-1], path)) for path in paths[b_prev][b_curr])


COST = {b1: {b2: f(25, b1, b2) for b2 in ("<", ">", "^", "v", "A")} for b1 in ("<", ">", "^", "v", "A")}
for r in COST:
    print(r, COST[r])


def cost(x: State, y: State) -> int:
    return COST[x.dir][y.dir]


def neighbors(x: State):
    next = {
        "1": {"<": None, ">": "2", "^": "4", "v": None, "A": "1"},
        "2": {"<": "1", ">": "3", "^": "5", "v": "0", "A": "2"},
        "3": {"<": "2", ">": None, "^": "6", "v": "A", "A": "3"},
        "4": {"<": None, ">": "5", "^": "7", "v": "1", "A": "4"},
        "5": {"<": "4", ">": "6", "^": "8", "v": "2", "A": "5"},
        "6": {"<": "5", ">": None, "^": "9", "v": "3", "A": "6"},
        "7": {"<": None, ">": "8", "^": None, "v": "4", "A": "7"},
        "8": {"<": "7", ">": "9", "^": None, "v": "5", "A": "8"},
        "9": {"<": "8", ">": None, "^": None, "v": "6", "A": "9"},
        "0": {"<": None, ">": "A", "^": "2", "v": None, "A": "0"},
        "A": {"<": "0", ">": None, "^": "3", "v": None, "A": "A"},
    }

    for dir in ("<", ">", "^", "v", "A"):
        num = next[x.num][dir]
        code = x.code

        if num is None:
            continue
        if dir == "A":
            if x.num != x.code[0]:
                continue
            else:
                code = x.code[1:]

        yield State(code, num, dir)


def dijkstra(s: State) -> int:
    dist = defaultdict(lambda: inf)
    todo = PriorityQueue()
    dist[s] = 0
    todo.put((dist[s], s))

    while not todo.empty():
        d: int
        x: State
        d, x = todo.get()

        if x.code == "":
            return d
        if d != dist[x]:
            continue

        for y in neighbors(x):
            if dist[x] + cost(x, y) < dist[y]:
                dist[y] = dist[x] + cost(x, y)
                todo.put((dist[y], y))

    return inf


codes = ["029A", "980A", "179A", "456A", "379A"]
codes = ["879A", "508A", "463A", "593A", "189A"]
print(sum(int(code[:-1]) * dijkstra(State(code, "A", "A")) for code in codes))
