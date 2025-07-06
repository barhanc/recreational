from typing import Callable


def parse_map(desc: str) -> Callable[[int], int]:
    lines = desc.splitlines()
    lines = lines[1:]  # strip the mapping name

    def f(x: int) -> int:
        for y0, x0, step in (map(int, line.split()) for line in lines):
            if x0 <= x <= x0 + step:
                return x + (y0 - x0)
        return x

    return f


with open("input.txt") as file:
    lines = file.read().split("\n\n")
    seeds = map(int, lines[0].strip("seeds: ").split())
    maps = [parse_map(desc) for desc in lines[1:]]

best = float("inf")
for seed in seeds:
    x = seed
    for f in maps:
        x = f(x)
    best = min(best, x)

print(best)
