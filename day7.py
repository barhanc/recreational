T, X = [], []

with open("input.txt") as f:
    for line in f.read().split("\n"):
        t, x = line.split(": ")
        T.append(int(t))
        X.append(list(map(lambda x: int(x), x.split(" "))))


# Ex.1.
def possible(t: int, xs: list[int]) -> bool:
    if len(xs) == 1:
        return t == xs[0]
    x, *xs = xs
    return possible(t - x, xs) or (possible(t // x, xs) if t % x == 0 else False)


print(sum(t for t, xs in zip(T, X) if possible(t, xs[::-1])))


from math import log10


# Ex.2.
# Notice that x || y = x * 10**(1 + int(log10(y))) + y
def possible(t: int, xs: list[int]) -> bool:
    if len(xs) == 1:
        return t == xs[0]

    x, *xs = xs
    d = 10 ** (1 + int(log10(x)))

    return (
        possible(t - x, xs)
        or (possible(t // x, xs) if t % x == 0 else False)
        or (possible((t - x) // d, xs) if (t - x) % d == 0 else False)
    )


print(sum(t for t, xs in zip(T, X) if possible(t, xs[::-1])))
