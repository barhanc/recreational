import numpy as np

grid = np.array([list(line.strip()) for line in open("input.txt").readlines()])
n, m = grid.shape

stars = [(r, c) for r in range(n) for c in range(m) if grid[r, c] == "#"]
cmask = np.all(grid == ".", axis=0)
rmask = np.all(grid == ".", axis=1)

ans = 0
expansion = 1000000

for i in range(len(stars)):
    for j in range(i + 1, len(stars)):
        ri, ci = stars[i]
        rj, cj = stars[j]
        rm = rmask[min(ri, rj) : max(ri, rj)]
        cm = cmask[min(ci, cj) : max(ci, cj)]
        ans += sum(expansion * rm + 1 * ~rm)
        ans += sum(expansion * cm + 1 * ~cm)

print(ans)
