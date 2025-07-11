"""
Given an array of distinct integers candidates and a target integer target, return a list of all
unique combinations of candidates where the chosen numbers sum to target. You may return the
combinations in any order.

The same number may be chosen from candidates an unlimited number of times. Two combinations are
unique if the frequency of at least one of the chosen numbers is different.

The test cases are generated such that the number of unique combinations that sum up to target is
less than 150 combinations for the given input.
"""

from functools import cache


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        @cache
        def rek(target: int) -> set[tuple[int]]:
            if target == 0:
                return {()}

            result = set()
            for c in candidates:
                if target - c >= 0:
                    result |= {tuple(sorted(s + (c,))) for s in rek(target - c)}
            
            return result

        return [list(s) for s in rek(target)]
