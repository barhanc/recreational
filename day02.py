xs = []
with open("input.txt", "r") as f:
    for line in f.read().split("\n"):
        xs.append([int(c) for c in line.split(" ")])


# Ex.1.
def cond(a: int, b: int, c: bool, lo: int = 1, hi: int = 3) -> bool:
    return (lo <= abs(a - b) <= hi) and (a < b) == c


def is_safe(x: list[int]) -> bool:
    if (n := len(x)) == 1:
        return True
    return all(cond(x[i], x[i + 1], x[0] < x[1]) for i in range(n - 1))


ans = sum(is_safe(x) for x in xs)
print(ans)


# Ex.2.
ans = sum(any(is_safe(x[:i] + x[i + 1 :]) for i in range(len(x))) for x in xs)
print(ans)
