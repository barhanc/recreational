"""
A company is planning to interview 2n people. Given the array costs where costs[i] = [aCosti,
bCosti], the cost of flying the ith person to city a is aCosti, and the cost of flying the ith
person to city b is bCosti.

Return the minimum cost to fly every person to a city such that exactly n people arrive in each
city.
"""

from collections import defaultdict
from math import inf


class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        F_curr = defaultdict(lambda: inf)
        F_curr[0] = 0

        for cost_a, cost_b in costs:
            F_next = defaultdict(lambda: inf)
            for x in F_curr:
                F_next[x + 1] = min(F_next[x + 1], F_curr[x] + cost_a)
                F_next[x - 1] = min(F_next[x - 1], F_curr[x] + cost_b)
            F_curr = F_next

        return min(cost for x, cost in F_curr.items() if x == 0)
