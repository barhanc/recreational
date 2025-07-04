from collections import defaultdict

grid = defaultdict(lambda: "#")

with open("input.txt") as file:
    for y, line in enumerate(reversed(file.readlines())):
        for x, tile in enumerate(line.strip()):
            grid[x + y * 1j] = tile

# ===========================
# PART 1
# ===========================
z = start = next(z for z, tile in grid.items() if tile == "S")

if grid[z + 1] in ("-", "J", "7"):
    dz = +1
if grid[z - 1] in ("-", "L", "F"):
    dz = -1
if grid[z + 1j] in ("|", "7", "F"):
    dz = +1j
if grid[z - 1j] in ("|", "L", "J"):
    dz = -1j

rot = {
    "L": {-1: -1j, -1j: +1j},
    "F": {-1: +1j, +1j: -1j},
    "J": {+1: +1j, -1j: -1j},
    "7": {+1: -1j, +1j: +1j},
}

curve = set()
while True:
    z += dz
    curve.add(z)
    if z == start:
        break
    if (tile := grid[z]) not in ("|", "-"):
        dz *= rot[tile][dz]

print(len(curve) // 2)

# ===========================
# PART 2
# ===========================
# TODO: Do this algorithmically
grid[start] = "J"

area = 0
for z in set(grid) - curve:
    cross = {"J": 0, "7": 0, "-": 0, "F": 0, "L": 0}
    for w in curve:
        if w.real == z.real and w.imag > z.imag and grid[w] != "|":
            cross[grid[w]] += 1

    if (cross["J"] + cross["7"] + cross["-"]) % 2 == 1 or (cross["F"] + cross["L"] + cross["-"]) % 2 == 1:
        area += 1

print(area)
