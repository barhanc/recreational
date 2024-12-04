from collections import Counter

xs, ys = [], []
with open("input.txt", "r") as f:
    for line in f.read().split("\n")[:-1]:
        x, y = line.split("   ")
        xs.append(int(x))
        ys.append(int(y))

# Ex.1.
d = sum(abs(x - y) for x, y in zip(sorted(xs), sorted(ys)))
print(d)

# Ex.2.
counter = Counter(ys)
s = sum(x * counter[x] for x in xs)
print(s)
