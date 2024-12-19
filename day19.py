import functools


@functools.cache
def ways(pat: str, strs: tuple[str]) -> int:
    if pat == "":
        return 1
    # For faster part 1 change `sum` to `any`
    return sum(ways(pat.removeprefix(s), strs) for s in strs if pat.startswith(s))


strs, pats = open("in.txt").read().split("\n\n")
strs = tuple(strs.split(", "))
pats = pats.split("\n")

# Part 1.
print(sum(ways(pat, strs) > 0 for pat in pats))

# Part 2.
print(sum(ways(pat, strs) for pat in pats))
