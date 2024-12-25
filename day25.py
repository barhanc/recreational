schematics = open("in.txt").read().split("\n\n")
keys, locks = set(), set()

for scheme in schematics:
    if scheme.startswith("#####"):
        keys.add(tuple(sum(c == "#" for c in row) for row in zip(*scheme.split("\n"))))
    if scheme.startswith("....."):
        locks.add(tuple(sum(c == "#" for c in row) for row in zip(*scheme.split("\n"))))


ans = 0
for key in keys:
    for lock in locks:
        if all(sum(p) <= 7 for p in zip(key, lock)):
            ans += 1
print(ans)
