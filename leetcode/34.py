"""
Given an array of integers nums sorted in non-decreasing order, find the starting and ending
position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.
"""

from bisect import bisect_left, bisect_right


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        i = bisect_left(nums, target)
        j = bisect_right(nums, target) - 1

        if 0 <= i < len(nums) and nums[i] == target:
            return [i, j]
        return [-1, -1]
