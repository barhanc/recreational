import re
import numpy as np

from numpy.typing import NDArray

type C = np.complexfloating


def input(path: str = "input.txt") -> tuple[NDArray[C], NDArray[C], dict[str, int]]:
    lines = open(path).read().splitlines()
    names = {m for l in lines for m in re.findall(r"\b[A-Z]+\b", l)}
    index = {name: i for i, name in enumerate(names)}

    lhs, rhs = [], []

    for l in lines:
        row = np.zeros(len(names), dtype=complex)

        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", l):
            v, x, y = m.groups()
            row[index[v]] = 1.0
            rhs.append(int(x) + 1j * int(y))

        elif m := re.fullmatch(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", l):
            v1, dx, dy, v2 = m.groups()
            row[index[v1]] = 1
            row[index[v2]] = -1
            rhs.append(int(dx) + 1j * int(dy))

        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", l):
            v1, v2, v3 = m.groups()
            row[index[v1]] = 1
            row[index[v2]] = -0.5
            row[index[v3]] = -0.5
            rhs.append(0 + 0j)

        lhs.append(row)

    return np.array(lhs, dtype=complex), np.array(rhs, dtype=complex), index


def task1(A: NDArray[C], b: NDArray[C], index: dict[str, int]) -> tuple[int, int]:
    sol, *_ = np.linalg.lstsq(A, b)
    z: complex = sol[index["SHOVEL"]]
    return round(z.real), round(z.imag)


def task2(A: NDArray[C], b: NDArray[C], index: dict[str, int]) -> tuple[int, int]:
    sol, *_ = np.linalg.lstsq(A, b)
    z: complex = sol[index["X"]]
    return round(z.real), round(z.imag)


if __name__ == "__main__":
    print(task1(*input()))
    print(task2(*input()))
