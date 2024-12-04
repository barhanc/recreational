import re


with open("input.txt") as f:
    rows = [line for line in f.read().split("\n")]

n, m = len(rows), len(rows[0])

cols = ["".join(rows[i][j] for i in range(n)) for j in range(m)]

diag_lr = []
diag_lr += [(i, 0, "".join(rows[i + j][j] for j in range(min(m, n - i)))) for i in range(0, n)]
diag_lr += [(0, j, "".join(rows[i][i + j] for i in range(min(n, m - j)))) for j in range(1, m)]

diag_rl = []
diag_rl += [(i, m - 1 - 0, "".join(rows[i + j][m - 1 - j] for j in range(min(m, n - i)))) for i in range(0, n)]
diag_rl += [(0, m - 1 - j, "".join(rows[i][m - 1 - i - j] for i in range(min(n, m - j)))) for j in range(1, m)]

diag = [line for *_, line in diag_lr + diag_rl]


# Ex.1.
def count_xmas(lines: list[str]) -> int:
    s = 0
    for line in lines:
        s += len(re.findall(r"XMAS", line))
        s += len(re.findall(r"SAMX", line))
    return s


print(count_xmas(rows) + count_xmas(cols) + count_xmas(diag))


# Ex.2.
lr = []
for i, j, line in diag_lr:
    for pat in (r"MAS", r"SAM"):
        for match in re.finditer(pat, line):
            d = sum(match.span()) // 2
            lr.append((i + d, j + d))

rl = []
for i, j, line in diag_rl:
    for pat in (r"MAS", r"SAM"):
        for match in re.finditer(pat, line):
            d = sum(match.span()) // 2
            rl.append((i + d, j - d))

print(len(set(rl) & set(lr)))
