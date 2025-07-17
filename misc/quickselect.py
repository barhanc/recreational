from copy import deepcopy
from typing import Sequence, Any


def quickselect(xs: Sequence[Any], k: int) -> Any:
    n = len(xs)
    xs = deepcopy(xs)

    def _partition(lo: int, hi: int):
        x = xs[hi]
        i = lo - 1
        for j in range(lo, hi):
            if xs[j] <= x:
                i += 1
                xs[i], xs[j] = xs[j], xs[i]

        xs[i + 1], xs[hi] = xs[hi], xs[i + 1]
        return i + 1

    def _select(lo: int = 0, hi: int = n - 1) -> Any:
        if lo == hi:
            return xs[lo]

        pivot = _partition(lo, hi)

        if pivot == k:
            return xs[pivot]
        elif k < pivot:
            return _select(lo, pivot - 1)
        else:
            return _select(pivot + 1, hi)

    return _select()


if __name__ == "__main__":
    xs = [1, 5, 2, 6, 34, 3, 73, 57, 68]
    k = 4
    assert quickselect(xs, k) == sorted(xs)[k]
    print("Tests passed!")