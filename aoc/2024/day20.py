from collections import defaultdict, deque
from itertools import product

grid = open("in.txt").read().split("\n")
H, W = len(grid), len(grid[0])
grid = {(x, y): grid[x][y] for x, y in product(range(H), range(W))}

inbounds = lambda x, y: 0 <= x < H and 0 <= y < W

s, *_ = [(x, y) for x, y in product(range(H), range(W)) if grid[x, y] == "S"]
t, *_ = [(x, y) for x, y in product(range(H), range(W)) if grid[x, y] == "E"]

grid[s] = "."
grid[t] = "."

dist = defaultdict(lambda: float("inf"))
todo = deque([s])
seen = defaultdict(lambda: False)
path = []  # there is only a single path from s to t

dist[s] = 0

while len(todo) > 0:
    x, y = todo.popleft()
    if seen[x, y]:
        continue
    seen[x, y] = True
    path.append((x, y))

    for dx, dy in ((0, +1), (0, -1), (+1, 0), (-1, 0)):
        if grid[x + dx, y + dy] == "." and dist[x, y] + 1 < dist[x + dx, y + dy] and not seen[x + dx, y + dy]:
            dist[x + dx, y + dy] = dist[x, y] + 1
            todo.append((x + dx, y + dy))

ans = 0
cheat_time = 20

for i, (x1, y1) in enumerate(path):
    for x2, y2 in path[i + 1 :]:
        if (d := (abs(x1 - x2) + abs(y1 - y2))) <= cheat_time and dist[x2, y2] - dist[x1, y1] >= d + 100:
            ans += 1
print(ans)
