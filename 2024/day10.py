from itertools import product

with open("input.txt") as f:
    M = [list(map(int, list(l))) for l in f.read().split("\n")]


# Ex.1.
def trails(M: list[list[int]], head: tuple[int, int], visited: list[list[int]] | None = None) -> int:
    h, w = len(M), len(M[0])
    x, y = head

    if visited is None:
        visited = [[False for _ in range(w)] for _ in range(h)]
    if visited[x][y]:
        return 0

    visited[x][y] = True

    if M[x][y] == 9:
        return 1

    return sum(
        trails(M, (x + dx, y + dy), visited)
        for dx, dy in [(0, +1), (0, -1), (+1, 0), (-1, 0)]
        if 0 <= x + dx < h and 0 <= y + dy < w and M[x + dx][y + dy] == M[x][y] + 1
    )


h, w = len(M), len(M[0])
print(sum(trails(M, (i, j)) for i, j in product(range(h), range(w)) if M[i][j] == 0))


# Ex.2.
def trails(M: list[list[int]], head: tuple[int, int]) -> int:
    h, w = len(M), len(M[0])
    x, y = head

    if M[x][y] == 9:
        return 1

    return sum(
        trails(M, (x + dx, y + dy))
        for dx, dy in [(0, +1), (0, -1), (+1, 0), (-1, 0)]
        if 0 <= x + dx < h and 0 <= y + dy < w and M[x + dx][y + dy] == M[x][y] + 1
    )


h, w = len(M), len(M[0])
print(sum(trails(M, (i, j)) for i, j in product(range(h), range(w)) if M[i][j] == 0))
