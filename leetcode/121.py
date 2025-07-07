"""
You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different
day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit,
return 0.
"""

from math import inf


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        T = len(prices)
        f_curr = {"B": 0, "S": -inf, "D": -inf}

        for t in range(T):
            f_next = {"B": -inf, "S": -inf, "D": -inf}
            for state in f_curr:
                if state == "B":  # Buying state
                    f_next["B"] = max(f_next["B"], f_curr["B"])
                    f_next["S"] = max(f_next["S"], f_curr["B"] - prices[t])
                if state == "S":  # Selling state
                    f_next["S"] = max(f_next["S"], f_curr["S"])
                    f_next["D"] = max(f_next["D"], f_curr["S"] + prices[t])
                if state == "D":  # "We are done" state
                    f_next["D"] = max(f_next["D"], f_curr["D"])
            f_curr = f_next

        return max(f_next.values())
