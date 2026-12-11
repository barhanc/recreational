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


# --- Part Two implemented by a local model ---
# Qwen 4 35B-A3B (qwen4:latest), running locally via Ollama on:
# NVIDIA GeForce GTX 1660 SUPER (6 GiB, driver 621.47, CUDA 13.5),
# Intel Core i9-12900KF (24 threads), 64 GiB RAM, WSL.


def task2(ops: list[Op], target: int = 2026) -> int:
    # Count starting accumulator values which end the program at `target`.
    # Propagate the set of "good" values backwards through the program,
    # keeping it as a sorted list of disjoint, merged inclusive intervals.
    states: list[tuple[int, int]] = [(target, target)]
    for op in reversed(ops):
        # Preimage of each state interval under the instruction's effect.
        # When the condition holds, acc becomes op.mul * acc + op.add;
        # otherwise acc is unchanged.
        if op.mul == +1:
            applied = [(lo - op.add, hi - op.add) for lo, hi in states]
        else:
            applied = [(op.add - hi, op.add - lo) for lo, hi in states]

        if op.thrs is None:  # unconditional
            states = merge(applied)
        elif op.ineq == "<":
            # Instruction runs only when acc < op.thrs.
            states = merge(clip(applied, hi=op.thrs - 1) + clip(states, lo=op.thrs))
        else:  # ">"
            # Instruction runs only when acc > op.thrs.
            states = merge(clip(applied, lo=op.thrs + 1) + clip(states, hi=op.thrs))

    return sum(hi - lo + 1 for lo, hi in states)


def merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def clip(intervals: list[tuple[int, int]], lo: int | None = None, hi: int | None = None) -> list[tuple[int, int]]:
    out = []
    for a, b in intervals:
        a = max(a, lo) if lo is not None else a
        b = min(b, hi) if hi is not None else b
        if a <= b:
            out.append((a, b))
    return out


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
