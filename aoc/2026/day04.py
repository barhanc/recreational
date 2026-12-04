def input(path: str = "input.txt") -> list[str]:
    return open(path, encoding="utf-8").read().split("\n")


def cost(code: str) -> int:
    L = len(code)
    for K in range(1, L + 1):
        R = lambda i: 1 + (L - i - 1) // K
        if all(len({code[i + j * K] for j in range(R(i))} - {"?"}) <= 1 for i in range(K)):
            return K
    return L


def task1(codes: list[str]) -> int:
    return sum(cost(code) for code in codes)


def task2(codes: list[str]) -> int:
    return cost("".join(codes))


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
