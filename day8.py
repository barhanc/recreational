from itertools import product
from collections import defaultdict

with open("input.txt") as f:
    board = [list(line) for line in f.read().split("\n")[:-1]]

h, w = len(board), len(board[0])

antennas = defaultdict(lambda: [])

for i, j in product(range(h), range(w)):
    if (t := board[i][j]) != ".":
        antennas[t].append((i,j))

# Ex.1.
unique_locations = set()

for positions in antennas.values():
    for i in range(len(positions)):
        for j in range(i+1, len(positions)):
            x_a, y_a = positions[i]
            x_b, y_b = positions[j]
            dx, dy = x_b - x_a, y_b - y_a

            x_c, y_c = x_b + dx, y_b + dy
            x_d, y_d = x_a - dx, y_a - dy
            
            unique_locations.add((x_c, y_c)) if 0 <= x_c < h and 0 <= y_c < w else ...
            unique_locations.add((x_d, y_d)) if 0 <= x_d < h and 0 <= y_d < w else ...

# print(unique_locations)
print(len(unique_locations))

# Ex.2.
unique_locations = set()

for positions in antennas.values():
    for i in range(len(positions)):
        for j in range(i+1, len(positions)):
            x_a, y_a = positions[i]
            x_b, y_b = positions[j]
            dx, dy = x_b - x_a, y_b - y_a

            x_c, y_c = x_b, y_b
            while 0 <= x_c < h and 0 <= y_c < w:
                unique_locations.add((x_c, y_c))
                x_c, y_c = x_c + dx, y_c + dy

            x_d, y_d = x_a, y_a
            while 0 <= x_d < h and 0 <= y_d < w:
                unique_locations.add((x_d, y_d))
                x_d, y_d = x_d - dx, y_d - dy

# print(unique_locations)
print(len(unique_locations))
