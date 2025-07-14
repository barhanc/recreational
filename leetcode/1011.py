"""
A conveyor belt has packages that must be shipped from one port to another within days days.

The ith package on the conveyor belt has a weight of weights[i]. Each day, we load the ship with
packages on the conveyor belt (in the order given by weights). We may not load more weight than the
maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor
belt being shipped within days days.
"""

"""
Recursive solution with memoization O(n**3) (too slow)

```
from functools import cache

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        N = len(weights)
        S = {(i, j): sum(weights[i:j]) for i in range(N) for j in range(i + 1, N + 1)}

        @cache
        def f(i: int, days: int) -> int:
            if i == N:
                return 0

            if days == 0:
                return float("inf")

            return min(max(S[i, j], f(j, days - 1)) for j in range(i + 1, len(weights) + 1))

        return f(0, days)
```
"""
from bisect import bisect_left


class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        def possible(capacity: int) -> bool:
            if any(w > capacity for w in weights):
                return False

            d, total = days, 0
            for w in weights:
                if total + w <= capacity:
                    total += w
                else:
                    total = w
                    d -= 1

            return d > 0

        return bisect_left(range(0, sum(weights) + 1), True, key=lambda cap: possible(cap))
