from collections import defaultdict
from queue import PriorityQueue
from dataclasses import dataclass, field
from typing import Any


@dataclass(order=True)
class Item:
    priority: int
    data: Any = field(compare=False)


with open("input.txt") as file:
    maze = [list(row) for row in file.read().split("\n")]

h, w = len(maze), len(maze[0])
s, *_ = [x + y * 1j for x in range(h) for y in range(w) if maze[x][y] == "S"]
t, *_ = [x + y * 1j for x in range(h) for y in range(w) if maze[x][y] == "E"]

maze = {x + y * 1j: maze[x][y] for x in range(h) for y in range(w)}
maze[s] = "."
maze[t] = "."

dist = defaultdict(lambda: float("inf"))
prev = defaultdict(lambda: set())
todo = PriorityQueue()
visited = defaultdict(lambda: False)

dist[s, 1j] = 0
todo.put(Item(0, (s, 1j)))
cost_mov, cost_rot = 1, 1_000

while not todo.empty():
    item: Item = todo.get()
    d, pos0, dir0 = item.priority, *item.data

    if visited[pos0, dir0]:
        continue

    visited[pos0, dir0] = True

    for mov, rot in [(dir0, 1), (0, +1j), (0, -1j)]:
        cost = int(cost_mov * abs(mov) + cost_rot * (rot * dir0 != dir0))
        pos, dir = pos0 + mov, dir0 * rot

        if maze[pos] == "." and dist[pos0, dir0] + cost <= dist[pos, dir]:
            dist[pos, dir] = dist[pos0, dir0] + cost
            todo.put(Item(dist[pos, dir], (pos, dir)))
            prev[pos, dir].add((pos0, dir0))


print(d := min(dist[t, dir] for dir in (+1, -1, +1j, -1j)))


sets: list[set] = [prev[t, dir] for dir in (+1, -1, +1j, -1j) if dist[t, dir] == d]
unique = set()
seen = set()
while sets:
    s = sets.pop()
    unique |= {pos for pos, _ in s}
    for x in s - seen:
        sets.append(prev[x])
        seen.add(x)


print(1 + len(unique))
