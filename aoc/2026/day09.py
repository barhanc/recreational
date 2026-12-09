from collections import deque, defaultdict

type Grid = defaultdict[tuple[int, int], str]


def input(path: str = "input.txt") -> Grid:
    g = defaultdict(lambda: "#")
    for x, l in enumerate(open(path).read().split("\n")):
        for y, s in enumerate(l):
            g[x, y] = s
    return g


TRANSITIONS = {
    "-": ((0, -1, "-LF"), (0, +1, "-J7"), (+1, 0, "-F7#"), (-1, 0, "-LJ#")),
    "|": ((-1, 0, "|7F"), (+1, 0, "|LJ"), (0, +1, "|FL#"), (0, -1, "|J7#")),
    "F": ((0, +1, "-7J"), (+1, 0, "|LJ"), (0, -1, "|7J#"), (-1, 0, "-JL#")),
    "7": ((0, -1, "-LF"), (+1, 0, "|LJ"), (-1, 0, "-LJ#"), (0, +1, "|LF#")),
    "L": ((0, +1, "-7J"), (-1, 0, "|7F"), (+1, 0, "-F7#"), (0, -1, "|7J#")),
    "J": ((0, -1, "-FL"), (-1, 0, "|F7"), (0, +1, "|FL#"), (+1, 0, "-F7#")),
}


def cost(grid: Grid) -> int:
    c = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(c[s] * (1 + x + 1000 * y) for (x, y), s in grid.items() if s in c)


def candidates(grid: Grid, x: int, y: int) -> set[str]:
    cands = set()
    for s, choices in TRANSITIONS.items():
        if all(grid[x + dx, y + dy] in allowed + "." for dx, dy, allowed in choices):
            cands.add(s)

    return cands


def fill(grid: Grid) -> Grid:
    g = grid.copy()
    todo = deque((i, j) for (i, j), s in g.items() if s == ".")

    while todo:
        x, y = todo.popleft()
        if g[x, y] != ".":
            continue

        cands = candidates(g, x, y)

        if len(cands) != 1:
            continue

        g[x, y] = cands.pop()
        for dx, dy in ((0, +1), (0, -1), (-1, 0), (+1, 0)):
            todo.append((x + dx, y + dy))

    return g


def disjoint(grid: Grid) -> bool:
    total = sum(1 for s in grid.values() if s != "#")
    seen = set()

    for start, s in grid.items():
        if start in seen or s not in TRANSITIONS:
            continue

        seen.add(start)

        x, y = start
        dx, dy, _ = TRANSITIONS[s][0]
        prev, curr, steps = start, (x + dx, y + dy), 1

        while curr != start:
            if curr in seen or grid[curr] not in TRANSITIONS:
                break

            seen.add(curr)

            x, y = curr
            p, q = ((x + dx, y + dy) for dx, dy, _ in TRANSITIONS[grid[curr]][:2])
            prev, curr, steps = curr, (q if p == prev else p), steps + 1

        else:
            return steps < total

    return False


def task1(grid: Grid) -> int:
    return cost(fill(grid))


# NOTE: is slow
def task2(grid: Grid) -> int:
    todo = [grid]

    while todo:
        g = fill(todo.pop())

        if disjoint(g):
            continue

        points = [(x, y) for (x, y), s in g.items() if s == "."]
        best = min(points, key=lambda p: len(candidates(g, *p)), default=None)

        if best is None:
            return cost(g)

        for s in candidates(g, *best):
            g_ = g.copy()
            g_[best] = s
            todo.append(g_)

    return -1


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
