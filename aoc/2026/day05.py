from itertools import product
from collections import deque


def input(path: str = "input.txt") -> list[str]:
    return open(path, encoding="utf-8").read().replace("[", "").replace("]", "").split(" ")


def press(button: str, num: str) -> str:
    if "->" in button:
        return num.replace(button[0], button[-1])
    if "*" in button:
        return str(int(num) * int(button[-1]))
    if "/" in button:
        return str(int(num) // int(button[-1]))
    if button == "oct":
        return oct(int(num)).replace("0o", "")
    if button == "bksp":
        return num[:-1] if len(num) > 1 else "0"
    return num + button if num != "0" else button


def task1(buttons: list[str]) -> int:
    nums = set()

    for bs in product(buttons, repeat=3):
        x = "0"
        for b in bs:
            x = press(b, x)
        nums.add(int(x))

    return sum(nums)


def task2(buttons: list[str]) -> int:
    seen = {"0"}
    todo = deque(["0"])

    while todo:
        x = todo.popleft()
        for b in buttons:
            if (y := press(b, x)) not in seen and len(y) <= 4:
                seen.add(y)
                todo.append(y)

    return sum(map(int, seen))


if __name__ == "__main__":
    print(task1(input()))
    print(task2(input()))
