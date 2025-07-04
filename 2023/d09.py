from itertools import pairwise

# ===========================
# PART 1
# ===========================
ans = 0
for line in open("input.txt").readlines():
    Y = [list(map(int, line.split()))]
    while any(y != 0 for y in Y[-1]):
        Y.append([b - a for a, b in pairwise(Y[-1])])
    ans += sum(ys[-1] for ys in Y)

print(ans)

# ===========================
# PART 2
# ===========================
ans = 0
for line in open("input.txt").readlines():
    Y = [list(map(int, line.split()))]
    while any(y != 0 for y in Y[-1]):
        Y.append([b - a for a, b in pairwise(Y[-1])])
    ans += sum(ys[0] * (-1) ** i for i, ys in enumerate(Y))

print(ans)
