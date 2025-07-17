"""
You are given an integer array coins representing coins of different denominations and an integer
amount representing a total amount of money.

Return the fewest number of coins that you need to make up that amount. If that amount of money
cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.
"""

from functools import cache


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        @cache
        def f(amount: int) -> int:
            if amount == 0:
                return 0
            if amount in coins:
                return 1
            if amount < min(coins):
                return float("inf")
            return 1 + min(f(amount - c) for c in coins)

        ans = f(amount)
        return ans if ans < float("inf") else -1
