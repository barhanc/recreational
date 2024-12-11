from math import log10

K = 75
f = [[None for _ in range(K + 1)] for _ in range(10)]

# fmt:off
for k in range(K + 1):
    for x in range(10):
        match x:
            case 0:
                f[x][k] = 1 if k == 0 else f[1][k - 1]
            case 1:
                f[x][k] = 2 ** max(0, k - 1) if k <= 2 else 2 * f[2][k - 3] + f[0][k - 3] + f[4][k - 3]
            case 2:
                f[x][k] = 2 ** max(0, k - 1) if k <= 2 else 2 * f[4][k - 3] + f[0][k - 3] + f[8][k - 3]
            case 3:
                f[x][k] = 2 ** max(0, k - 1) if k <= 2 else f[6][k - 3] + f[0][k - 3] + f[7][k - 3] + f[2][k - 3]
            case 4:
                f[x][k] = 2 ** max(0, k - 1) if k <= 2 else f[8][k - 3] + f[0][k - 3] + f[9][k - 3] + f[6][k - 3]
            case 5:
                f[x][k] = 2 ** max(0, k - 2) if k <= 4 else 2 * f[2][k - 5] + 2 * f[0][k - 5] + f[4][k - 5] + 3 * f[8][k - 5]
            case 6:
                f[x][k] = 2 ** max(0, k - 2) if k <= 4 else f[2][k - 5] + 2 * f[4][k - 5] + 2 * f[5][k - 5] + f[7][k - 5] + f[9][k - 5] + f[6][k - 5]
            case 7:
                f[x][k] = 2 ** max(0, k - 2) if k <= 4 else 2 * f[2][k - 5] + f[8][k - 5] + 2 * f[6][k - 5] + f[7][k - 5] + f[0][k - 5] + f[3][k - 5]
            case 8:
                f[x][k] = 2 ** max(0, k - 2) if k <= 4 else f[3][k - 5] + 2 * f[2][k - 5] + 2 * f[7][k - 5] + f[6][k - 5] + f[8][k - 4]
            case 9:
                f[x][k] = 2 ** max(0, k - 2) if k <= 4 else f[3][k - 5] + 2 * f[6][k - 5] + 2 * f[8][k - 5] + f[9][k - 5] + f[1][k - 5] + f[4][k - 5]
# fmt:on

with open("input.txt") as file:
    xs = [int(x) for x in file.read().split(" ")]

n = 0
for k in range(K):
    ys = []
    for x in xs:
        if x == 0 or int(log10(x)) == 0:
            n += f[x][K - k]
        elif (d := 1 + int(log10(x))) % 2 == 0:
            ys.append(x // 10 ** (d // 2))
            ys.append(x % 10 ** (d // 2))
        else:
            ys.append(2024 * x)
    xs = ys

n += len(xs)
print(n)
