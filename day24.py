from collections import defaultdict
from dataclasses import dataclass
from functools import reduce
from itertools import chain
from typing import Callable, Sequence, Optional


@dataclass
class Node:
    id: str
    val: Optional[int] = None
    eval: Optional[Callable[[Sequence[int]], int]] = None
    prev: Optional[Sequence["Node"]] = None


OPS = {
    "AND": lambda xs: reduce(lambda x, y: x & y, xs),
    "XOR": lambda xs: reduce(lambda x, y: x ^ y, xs),
    "OR": lambda xs: reduce(lambda x, y: x | y, xs),
}
nodes: dict[str, Node] = {}

with open("in.txt") as file:
    values, edges = file.read().split("\n\n")

    for node in values.split("\n"):
        id, val = node.split(": ")
        nodes[id] = Node(id, int(val))

    for edge in edges.split("\n"):
        lhs, resid = edge.split(" -> ")
        lid, op, rid = lhs.split(" ")

        if lid not in nodes:
            nodes[lid] = Node(lid)
        if rid not in nodes:
            nodes[rid] = Node(rid)
        if resid not in nodes:
            nodes[resid] = Node(id=resid, prev=[nodes[lid], nodes[rid]], eval=OPS[op])
        else:
            nodes[resid].prev = [nodes[lid], nodes[rid]]
            nodes[resid].eval = OPS[op]


def toposort(x: Node, visited: defaultdict[str, bool]) -> list[Node]:
    visited[x.id] = True
    if x.prev is None:
        return [x]
    return list(chain(*(toposort(y, visited) for y in x.prev if not visited[y.id]))) + [x]


visited = defaultdict(lambda: False)
order = list(chain(*(toposort(x, visited) for x in nodes.values() if not visited[x.id])))

for node in order:
    print(node)

for node in order:
    if node.prev is not None:
        node.val = node.eval([x.val for x in node.prev])

xs = sorted([x for x in order if x.id.startswith("x")], key=lambda node: node.id)
ys = sorted([y for y in order if y.id.startswith("y")], key=lambda node: node.id)
zs = sorted([z for z in order if z.id.startswith("z")], key=lambda node: node.id)

print(sum(x.val * 2**i for i, x in enumerate(xs)))
print(sum(y.val * 2**i for i, y in enumerate(ys)))
print(sum(z.val * 2**i for i, z in enumerate(zs)))
