import numpy as np

ans = 0
smudges = 1
mr, mc = 100, 1

for lines in open("input.txt").read().split("\n\n"):
    grid = np.array([list(line) for line in lines.splitlines()])
    nrow, ncol = grid.shape

    for r in range(nrow - 1):
        d = min(r, nrow - r - 2)
        if np.sum(grid[r - d : r + 1, :] != grid[r + 1 : r + d + 2, :][::-1, :]) == smudges:
            ans += mr * (r + 1)
            break

    for c in range(ncol - 1):
        d = min(c, ncol - c - 2)
        if np.sum(grid[:, c - d : c + 1] != grid[:, c + 1 : c + d + 2][:, ::-1]) == smudges:
            ans += mc * (c + 1)
            break

print(ans)
