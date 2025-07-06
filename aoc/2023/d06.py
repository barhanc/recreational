from math import sqrt, ceil, floor

times, dists = open("input.txt").readlines()
times, dists = map(int, times.strip("Time:").split()), map(int, dists.strip("Distance:").split())

ans = 1
for t, x in zip(times, dists):
    Δ = t**2 - 4 * x
    t1, t2 = ceil(0.5 * (t - sqrt(Δ))), floor(0.5 * (t + sqrt(Δ)))

    if (t - t1) * t1 == x:
        t1 += 1
    if (t - t2) * t2 == x:
        t2 -= 1

    ans *= t2 - t1 + 1

print(ans)