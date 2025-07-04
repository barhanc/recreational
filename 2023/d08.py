from itertools import cycle
from math import gcd

lines = open("input.txt").readlines()
directions = lines[0].strip()

network: dict[str, dict[str, str]] = {}
for line in lines[2:]:
    line = line.replace(" ", "").replace("(", "").replace(")", "").replace("\n", "")
    curr, next = line.split("=")
    next_l, next_r = next.split(",")
    network[curr] = {"L": next_l, "R": next_r}

# ===========================
# PART 1
# ===========================

node = "AAA"
steps = 0
for dir in cycle(directions):
    if node == "ZZZ":
        break
    node = network[node][dir]
    steps += 1

print(steps)

# ===========================
# PART 2
# ===========================

nodes = [node for node in network if node.endswith("A")]
step_list = []

for node in nodes:
    steps = 0
    for dir in cycle(directions):
        if node.endswith("Z"):
            break
        node = network[node][dir]
        steps += 1
    step_list.append(steps)


def lcm(*xs: int) -> int:
    a, b, *xs = xs
    y = abs(a * b) // gcd(a, b)
    for n in xs:
        y = abs(y * n) // gcd(y, n)
    return y


print(lcm(*step_list))
