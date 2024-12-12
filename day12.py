from itertools import product

with open("input.txt") as file:
    M = [list(l) for l in file.read().split("\n")]

nr, nc = len(M), len(M[0])


def inbounds(x: int, y: int) -> bool:
    return 0 <= x < nr and 0 <= y < nc


def perimeter(x: int, y: int) -> int:
    ds = ((0, +1), (0, -1), (+1, 0), (-1, 0))
    return sum(not inbounds(x + dx, y + dy) or M[x + dx][y + dy] != M[x][y] for dx, dy in ds)


def corners(x: int, y: int) -> int:
    ds = ((-1, -1), (-1, +1), (+1, -1), (+1, +1))

    cond_cx = lambda u, v: (not inbounds(u, y) or M[u][y] != M[x][y]) and (not inbounds(x, v) or M[x][v] != M[x][y])
    cond_cv = lambda u, v: inbounds(u, y) and inbounds(x, v) and M[u][y] == M[x][v] == M[x][y] != M[u][v]

    cnvx = sum(cond_cx(x + dx, y + dy) for dx, dy in ds)
    cncv = sum(cond_cv(x + dx, y + dy) for dx, dy in ds)

    return cnvx + cncv


def visit(x: int, y: int, visited: list[list[bool]]) -> tuple[int, int]:
    visited[x][y] = True

    ds = ((0, +1), (0, -1), (+1, 0), (-1, 0))
    A, P, C = 1, perimeter(x, y), corners(x, y)

    for dx, dy in ds:
        if inbounds(x + dx, y + dy) and M[x + dx][y + dy] == M[x][y] and not visited[x + dx][y + dy]:
            a, p, c = visit(x + dx, y + dy, visited)
            A, P, C = A + a, P + p, C + c
    return A, P, C


cost1, cost2 = 0, 0
visited = [[False for _ in range(nc)] for _ in range(nr)]

for x, y in product(range(nr), range(nc)):
    if not visited[x][y]:
        A, P, C = visit(x, y, visited)
        cost1 += A * P
        cost2 += A * C

print(cost1, cost2)
