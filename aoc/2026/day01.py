from math import prod
from collections import Counter


def input(path: str = "input.txt") -> list[int]:
    return list(map(int, open(path, encoding="utf-8").readlines()))


def task1(xs: list[int], k: int = 3) -> int:
    return prod(x for (x, _) in Counter(xs).most_common(k))


def task2(xs: list[int], k: int = 3) -> int:
    return prod(x for (x, _) in Counter(xs).most_common()[-k:])


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
