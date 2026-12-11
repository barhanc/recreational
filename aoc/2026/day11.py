import re
from typing import NamedTuple

Op = NamedTuple("Op", [("mul", int), ("add", int), ("ineq", str | None), ("thrs", int | None)])
cmp = {">": lambda a, b: a > b, "<": lambda a, b: a < b, None: lambda *_: True}
regex = r"acc = (-?\d+|acc) ([+-]) (-?(?:\d+|acc))(?: if acc ([<>]) (-?\d+))?"


def input(path: str = "input.txt") -> list[Op]:
    ops = []
    for l in open(path):
        if m := re.fullmatch(regex, l.strip()):
            op1, sign, op2, ineq, thrs = m.groups()

            if ineq and thrs:
                thrs = int(thrs)
            else:
                ineq, thrs = None, None

            match (op1, op2, sign):
                case ("acc", _, "+"):
                    ops.append(Op(mul=+1, add=int(op2), ineq=ineq, thrs=thrs))
                case (_, "acc", "-"):
                    ops.append(Op(mul=-1, add=int(op1), ineq=ineq, thrs=thrs))

    return ops


def task1(ops: list[Op], acc: int = 2026) -> int:
    for op in ops:
        pred = cmp[op.ineq](acc, op.thrs)
        acc = (op.mul * acc + op.add) * pred + acc * (1 - pred)
    return acc


def task2(ops: list[Op], acc: int = 2026) -> int: ...


if __name__ == "__main__":
    print(task1(input()))
    # print(task2(input()))
