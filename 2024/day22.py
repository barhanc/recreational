from collections import defaultdict


def transmute(n: int, k: int):
    yield n % 10
    for _ in range(k):
        n = ((n << 6) ^ n) % 2**24
        n = ((n >> 5) ^ n) % 2**24
        n = ((n << 11) ^ n) % 2**24
        yield n % 10


k = 2000
nums = list(map(int, open("in.txt").read().split("\n")))
cost = defaultdict(lambda: 0)

for n in nums:
    prices = [i for i in transmute(n, k)]
    seen = set()
    for j in range(k - 4):
        seq = tuple(pa - pb for pa, pb in zip(prices[j + 1 : j + 5], prices[j : j + 4]))
        if seq in seen:
            continue
        seen.add(seq)
        cost[seq] += prices[j + 4]

print(max(cost.values()))
