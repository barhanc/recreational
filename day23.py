from tqdm import tqdm
from math import prod, factorial
from itertools import combinations, product
from collections import defaultdict

Graph = defaultdict[str, set[str]]

E: list[list[str]] = list(map(lambda e: e.split("-"), open("in.txt").read().split("\n")))
V: set[str] = set()
G: Graph = defaultdict(lambda: set())

for u, v in E:
    V.add(u)
    V.add(v)
    G[u].add(v)
    G[v].add(u)

# Part 1.

r = 3
cnt = 0
for g in tqdm(combinations(V, r), total=prod(len(V) - i for i in range(r)) // factorial(r)):
    if not any(u.startswith("t") for u in g):
        continue
    if all(u == v or u in G[v] for u, v in product(g, g)):
        cnt += 1
print(cnt)


# Part 2.
def BronKerbosch(G: Graph, R: set[str], P: set[str], X: set[str]) -> set[str]:
    if len(P) == 0 and len(X) == 0:
        return R
    best = set()
    for v in P.copy():
        best = max(best, BronKerbosch(G, R | {v}, P & G[v], X & G[v]), key=len)
        P, X = P - {v}, X | {v}
    return best


print(",".join(sorted(BronKerbosch(G, R=set(), P=V, X=set()))))
