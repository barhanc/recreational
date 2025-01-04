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
e = set()

with open("in.txt") as file:
    values, edges = file.read().split("\n\n")

    for node in values.split("\n"):
        id, val = node.split(": ")
        nodes[id] = Node(id, int(val))

    for edge in edges.split("\n"):
        lhs, resid = edge.split(" -> ")
        lid, op, rid = lhs.split(" ")
        e.add((lid, resid))
        e.add((rid, resid))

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
    if node.prev is not None:
        node.val = node.eval([x.val for x in node.prev])

xs = sorted([x for x in order if x.id.startswith("x")], key=lambda node: node.id)
ys = sorted([y for y in order if y.id.startswith("y")], key=lambda node: node.id)
zs = sorted([z for z in order if z.id.startswith("z")], key=lambda node: node.id)

print(sum(x.val * 2**i for i, x in enumerate(xs)))
print(sum(y.val * 2**i for i, y in enumerate(ys)))
print(sum(z.val * 2**i for i, z in enumerate(zs)))

# Part 2.

wires = {}
operations = []


def process(op, op1, op2):
    if op == "AND":
        return op1 & op2
    elif op == "OR":
        return op1 | op2
    elif op == "XOR":
        return op1 ^ op2


highest_z = "z00"
data = open("in.txt").read().split("\n")
for line in data:
    if ":" in line:
        wire, value = line.split(": ")
        wires[wire] = int(value)
    elif "->" in line:
        op1, op, op2, _, res = line.split(" ")
        operations.append((op1, op, op2, res))
        if res[0] == "z" and int(res[1:]) > int(highest_z[1:]):
            highest_z = res

wrong = set()
for op1, op, op2, res in operations:
    if res[0] == "z" and op != "XOR" and res != highest_z:
        wrong.add(res)
    if (
        op == "XOR"
        and res[0] not in ["x", "y", "z"]
        and op1[0] not in ["x", "y", "z"]
        and op2[0] not in ["x", "y", "z"]
    ):
        wrong.add(res)
    if op == "AND" and "x00" not in [op1, op2]:
        for subop1, subop, subop2, subres in operations:
            if (res == subop1 or res == subop2) and subop != "OR":
                wrong.add(res)
    if op == "XOR":
        for subop1, subop, subop2, subres in operations:
            if (res == subop1 or res == subop2) and subop == "OR":
                wrong.add(res)

while len(operations):
    op1, op, op2, res = operations.pop(0)
    if op1 in wires and op2 in wires:
        wires[res] = process(op, wires[op1], wires[op2])
    else:
        operations.append((op1, op, op2, res))

bits = [str(wires[wire]) for wire in sorted(wires, reverse=True) if wire[0] == "z"]
print(int("".join(bits), 2))
print(",".join(sorted(wrong)))
