from tqdm import tqdm
from functools import cache


@cache
def f(s: str, chunks: tuple[int, ...], i: int = 0) -> int:
    if i == len(s):
        if tuple(len(ch) for ch in s.split(".") if ch != "") == chunks:
            return 1
        return 0

    if s[i] == ".":
        n = sum(1 for ch in s[:i].split(".") if ch != "")
        if tuple(len(ch) for ch in s[:i].split(".") if ch != "") != chunks[:n]:
            return 0

    if s[i] == "?":
        n = sum(1 for ch in s[:i].split(".") if ch != "")
        y = f(s[:i], chunks[:n], i=0) * f(s[i + 1 :], chunks[n:], i=0)
        y += f(s[:i] + "#" + s[i + 1 :], chunks, i + 1)
        return y

    return f(s, chunks, i + 1)


ans = 0
repeats = 5

for line in tqdm(open("input.txt").readlines()):
    s, chunks = line.split()
    s = "?".join(s for _ in range(repeats))
    chunks = tuple(int(chunk) for chunk in chunks.split(","))
    chunks *= repeats

    ans += f(s, chunks)

print(ans)
