import re
import math
from functools import cache


def input(path: str = "input.txt") -> tuple[str, int, int]:
    l = open(path, encoding="utf-8").read()
    if m := re.fullmatch(r"Seed: ([a-z]+)\nPassword start: (\d+)\nPassword length: (\d+)", l):
        seed, start, length = m.groups()
        return seed, int(start), int(length)
    assert False


@cache
def find(i: int, seed: str) -> str:
    if i < len(seed):
        return seed[i]

    t = (math.isqrt(8 * (i - len(seed)) + 1) - 1) // 2
    n = len(seed) + (t * (t + 1)) // 2

    return find(2 * t - (i - n), seed)


def task1(seed: str, start: int, length: int) -> str:
    return "".join(find(start - 1 + i, seed) for i in range(length))


def task2(seed: str, start: int, length: int, offset: int = 10**14) -> str:
    return "".join(find(start - 1 + i + offset, seed) for i in range(length))


if __name__ == "__main__":
    print(task1(*input()))
    print(task2(*input()))
