"""
You have n dice, and each dice has k faces numbered from 1 to k.

Given three integers n, k, and target, return the number of possible ways (out of the kn total ways)
to roll the dice, so the sum of the face-up numbers equals target. Since the answer may be too
large, return it modulo 109 + 7.
"""

from functools import cache


class Solution:
    @cache
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        M = 10**9 + 7
        if n == 1:
            return 1 if 1 <= target <= k else 0
        return sum(self.numRollsToTarget(n - 1, k, target - j) % M for j in range(1, k + 1)) % M
