"""
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the
majority element always exists in the array.
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        m, c = None, 0
        for x in nums:
            if c == 0:
                m = x
                c = 1
            elif m == x:
                c += 1
            else:
                c -= 1

        return m
