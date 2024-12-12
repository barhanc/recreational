from itertools import product

with open("input.txt") as file:
    M = [list(l) for l in file.read().split("\n")]

nr, nc = len(M), len(M[0])


def inbounds(x, y):
    return 0 <= x < nr and 0 <= y < nc


# Ex.1.


def perimeter(x: int, y: int) -> int:
    ds = ((0, +1), (0, -1), (+1, 0), (-1, 0))
    return sum(not inbounds(x + dx, y + dy) or M[x + dx][y + dy] != M[x][y] for dx, dy in ds)


def visit(x: int, y: int, visited: list[list[bool]]) -> tuple[int, int]:
    visited[x][y] = True

    ds = ((0, +1), (0, -1), (+1, 0), (-1, 0))
    A, P = 1, perimeter(x, y)

    for dx, dy in ds:
        if inbounds(x + dx, y + dy) and M[x + dx][y + dy] == M[x][y] and not visited[x + dx][y + dy]:
            a, p = visit(x + dx, y + dy, visited)
            A, P = A + a, P + p
    return A, P


cost = 0
visited = [[False for _ in range(nc)] for _ in range(nr)]

for x, y in product(range(nr), range(nc)):
    if not visited[x][y]:
        A, P = visit(x, y, visited)
        cost += A * P

print(cost)

# Ex.2.


def vertices(x: int, y: int) -> int:
    ds = ((-1, -1), (-1, +1), (+1, -1), (+1, +1))

    cond_cx = lambda u, v: (not inbounds(u, y) or M[u][y] != M[x][y]) and (not inbounds(x, v) or M[x][v] != M[x][y])
    cond_cv = lambda u, v: inbounds(u, y) and inbounds(x, v) and M[u][y] == M[x][v] == M[x][y] != M[u][v]

    cnvx = sum(cond_cx(x + dx, y + dy) for dx, dy in ds)
    cncv = sum(cond_cv(x + dx, y + dy) for dx, dy in ds)

    return cnvx + cncv


def visit(x: int, y: int, visited: list[list[bool]]) -> tuple[int, int]:
    visited[x][y] = True

    ds = ((0, +1), (0, -1), (+1, 0), (-1, 0))
    A, V = 1, vertices(x, y)

    for dx, dy in ds:
        if inbounds(x + dx, y + dy) and M[x + dx][y + dy] == M[x][y] and not visited[x + dx][y + dy]:
            a, v = visit(x + dx, y + dy, visited)
            A, V = A + a, V + v
    return A, V


cost = 0
visited = [[False for _ in range(nc)] for _ in range(nr)]

for x, y in product(range(nr), range(nc)):
    if not visited[x][y]:
        A, V = visit(x, y, visited)
        cost += A * V

print(cost)
