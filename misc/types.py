from typing import Callable, Hashable


def cache[KT: Hashable, VT](f: Callable[[KT], VT]) -> Callable[[KT], VT]:
    mem = {}

    def g(x: KT) -> VT:
        if x not in mem:
            mem[x] = f(x)
        return mem[x]

    return g


@cache
def fib(x: int) -> int:
    if x < 0:
        raise ValueError(f"Expected `x` to be nonnegative, but got {x=}")
    if x <= 1:
        return x
    return fib(x - 1) + fib(x - 2)


if __name__ == "__main__":
    print(fib(10))
