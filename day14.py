import sys, os
import time

from math import prod

H, W = 103, 101

# Ex.1.
# t = 100
# qc = [0, 0, 0, 0]

# with open("input.txt") as file:
#     for line in file.read().split("\n"):
#         x0, y0, vx, vy = map(int, line.replace("p=", "").replace(" v=", ",").split(","))
#         x = (x0 + vx * t) % W
#         y = (y0 + vy * t) % H

#         if 0 <= x < W // 2 and 0 <= y < H // 2:
#             qc[0] += 1
#         if W - 1 - W // 2 < x < W and 0 <= y < H // 2:
#             qc[1] += 1
#         if 0 <= x < W // 2 and H - 1 - H // 2 < y < H:
#             qc[2] += 1
#         if W - 1 - W // 2 < x < W and H - 1 - H // 2 < y < H:
#             qc[3] += 1
# print(prod(qc))

from re import findall

data = open("input.txt").read()
W, H = 101, 103

robots = [[int(n) for n in findall(r"(-?\d+)", item)] for item in data.split("\n")]


def simulate(t):
    return [((sx + t * vx) % W, (sy + t * vy) % H) for (sx, sy, vx, vy) in robots]


from statistics import variance

bx, bxvar, by, byvar = 0, 10 * 100, 0, 10 * 1000
for t in range(max(W, H)):
    xs, ys = zip(*simulate(t))
    if (xvar := variance(xs)) < bxvar:
        bx, bxvar = t, xvar
    if (yvar := variance(ys)) < byvar:
        by, byvar = t, yvar
print("Part 2:", bx + ((pow(W, -1, H) * (by - bx)) % H) * W)
