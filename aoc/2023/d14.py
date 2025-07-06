grid = open("input.txt").read().splitlines()
grid = ["".join(chars) for chars in zip(*grid)]

ans = 0
nrow = len(grid)

for row in grid:
    for chunk, i in zip(row.split("#"), [-1] + [i for i, c in enumerate(row) if c == "#"]):
        n = chunk.count("O")
        ans += (nrow - i - 1) * n - (n * (n - 1)) // 2

print(ans)
