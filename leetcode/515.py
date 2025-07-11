"""
Given the root of a binary tree, return an array of the largest value in each row of the tree
(0-indexed).
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from math import inf
from typing import Optional
from itertools import zip_longest as zipl


class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> list[int]:
        if not root:
            return []
        return [root.val] + [
            max(a, b)
            for a, b in zipl(
                self.largestValues(root.left),
                self.largestValues(root.right),
                fillvalue=-inf,
            )
        ]
