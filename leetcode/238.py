"""
Given an integer array nums, return an array answer such that answer[i] is equal to the product of
all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        a = [1]  # NOTE: We use only single additional array with O(n) capacity
        for x in reversed(nums):
            a.append(a[-1] * x)

        a, p = a[::-1], 1
        for i, x in enumerate(nums):
            a[i], p = p * a[i + 1], p * x

        return a[:-1]
