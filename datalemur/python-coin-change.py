"""
You are given an integer array `coins` representing coins of different denominations and an integer
`target_amount` representing a total amount of money.

Return the fewest number of coins that you need to make up that amount. If that amount of money
cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.
"""

from math import inf
from functools import cache


def coin_change(coins: list[int], target_amount: int) -> int:
    coins = set(coins)

    @cache
    def rek(target: int) -> int:
        if target == 0:
            return 0
        if all(target - coin < 0 for coin in coins):
            return +inf

        return 1 + min(rek(target - coin) for coin in coins if target - coin >= 0)

    ans = rek(target_amount)
    return ans if ans < +inf else -1
