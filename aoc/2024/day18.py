from math import inf
from bisect import bisect_left
from collections import defaultdict, deque


W, H = 71, 71
BLOCKS = [complex(*map(int, row.split(","))) for row in open("in.txt").read().split("\n")]


def inbounds(z: complex) -> bool:
    return 0 <= z.real < H and 0 <= z.imag < W


def bfs(s: complex, t: complex, blocked: set[complex]) -> int:
    todo = deque([s])
    done = defaultdict(lambda: False)
    dist = defaultdict(lambda: inf)
    dist[s] = 0

    while todo:
        z = todo.popleft()

        if done[z]:
            continue
        if z == t:
            break

        done[z] = True

        for dz in (+1, -1, +1j, -1j):
            if inbounds(z + dz) and not done[z + dz] and z + dz not in blocked:
                dist[z + dz] = dist[z] + 1
                todo.append(z + dz)

    return dist[t]


# Part 1.
s, t = 0 + 0j, (H - 1) + (W - 1) * 1j
print(bfs(s, t, set(BLOCKS[:1024])))

# Part 2.
i = bisect_left(range(len(BLOCKS)), True, key=lambda i: bfs(s, t, set(BLOCKS[: i + 1])) == inf)
print(BLOCKS[i])
