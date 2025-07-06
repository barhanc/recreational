with open("input.txt") as f:
    disk = f.read()

# Ex.1.
blocks = list(enumerate(map(int, disk[0::2])))
spaces = list(map(int, list(disk[1::2])))

ans = 0
i, b = 0, True

while len(blocks) > 0:

    # print(blocks)
    # print(spaces)
    # print(b)
    # print("=" * 42)

    if b or len(spaces) == 0:
        idx, blk = blocks[0]
        ans += idx * (blk + 2 * i - 1) * blk // 2
        blocks = blocks[1:]
        spaces = spaces
        b = not b
        i += blk
    else:
        sz = spaces[0]
        idx, blk = blocks[-1]
        m = min(sz, blk)

        spaces[0] -= m
        blocks[-1] = (idx, blk - m)
        b = spaces[0] == 0

        if spaces[0] == 0:
            spaces = spaces[1:]
        if blk - m == 0:
            blocks = blocks[:-1]

        ans += idx * (m + 2 * i - 1) * m // 2
        i += m

print(ans)


# Ex.2.

X = []

i = 0
for s in map(int, disk):
    X.append((i, s))
    i += s

blocks = list(enumerate(X[0::2]))
spaces = X[1::2]

ans = 0
for id, (pos, blk) in reversed(blocks):
    flag = False
    # print(pos, id, blk)
    for i, (spos, sz) in enumerate(spaces):
        if sz >= blk and spos < pos:
            # print(spos, sz)
            ans += id * (2 * spos + blk - 1) * blk // 2
            spaces[i] = (spos + blk, sz - blk)
            flag = True
            break
    if not flag:
        # print("Else")
        ans += id * (2 * pos + blk - 1) * blk // 2

    # print(ans)
    # print("*" * 80)

print(ans)
