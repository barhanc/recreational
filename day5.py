from functools import cmp_to_key

rules: set[tuple[int, int]] = set()
pages: list[list[int]] = []

with open("rules.txt") as f:
    for line in f.read().split("\n"):
        a, b = line.split("|")
        rules.add((int(a), int(b)))

with open("pages.txt") as f:
    for line in f.read().split("\n"):
        pages.append(list(map(lambda x: int(x), line.split(","))))


def cmp(a: int, b: int):
    if (a, b) in rules:
        return -1
    elif (b, a) in rules:
        return +1
    elif a == b:
        return 0


# Ex.1.
ans1 = 0
# Ex.2.
ans2 = 0

for page in pages:
    if not any(a in page and b in page and page.index(a) > page.index(b) for a, b in rules):
        ans1 += page[len(page) // 2]
    else:
        ans2 += sorted(page, key=cmp_to_key(cmp))[len(page) // 2]

print(ans1)
print(ans2)
