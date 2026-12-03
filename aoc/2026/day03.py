from itertools import product, combinations


def input(path: str = "input.txt") -> list[str]:
    return open(path, encoding="utf-8").read().split("\n")


def task1(grid: list[str]) -> int:
    n, m = len(grid), len(grid[0])
    trees = {x + 1j * y for x, y in product(range(n), range(m)) if grid[x][y] == "#"}
    total = sum(
        # fmt:off
        (z1.imag == z2.imag or z1.real == z2.real)
        and z1 + 1j * (z2 - z1) in trees
        and z2 + 1j * (z2 - z1) in trees
        for z1, z2 in combinations(trees, 2)
    )
    return total // 2


def task2(grid: list[str]) -> int:
    n, m = len(grid), len(grid[0])
    trees = {x + 1j * y for x, y in product(range(n), range(m)) if grid[x][y] == "#"}
    total = sum(
        # fmt:off
        z1 + 1j * (z2 - z1) in trees and z2 + 1j * (z2 - z1) in trees
        for z1, z2 in combinations(trees, 2)
    )
    return total // 2


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
