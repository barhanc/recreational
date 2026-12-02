from itertools import product
from collections import Counter


def input(path: str = "input.txt") -> str:
    return open(path, encoding="utf-8").read()


d = lambda i, j: (j - i) + 6 * (j <= i)


def task1(program: str) -> int:
    dist = {(x, y): d(i, j) for (i, x), (j, y) in product(enumerate("roygbv"), repeat=2)}
    prev, total = "r", 0

    for next in program:
        total += dist[prev, next]
        prev = next

    return total


def task2(program: str) -> int:
    dist = {(x, y): d(i, j) for (i, x), (j, y) in product(enumerate("roygbv"), repeat=2)}
    prev, total = "r", 0
    counter = Counter(program)

    for next in "rvbgyo":
        if counter[next] == 0:
            continue
        total += dist[prev, next] + dist[next, next] * (counter[next] - 1)
        prev = next

    return total


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
