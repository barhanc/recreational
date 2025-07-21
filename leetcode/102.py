"""
Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from
left to right, level by level).
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional
from itertools import zip_longest


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        if not root:
            return []

        return [[root.val]] + [
            l + r
            for l, r in zip_longest(
                self.levelOrder(root.left),
                self.levelOrder(root.right),
                fillvalue=[],
            )
        ]
