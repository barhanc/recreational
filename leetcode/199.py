"""
Given the root of a binary tree, imagine yourself standing on the right side of it, return the
values of the nodes you can see ordered from top to bottom.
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
    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:
        if not root:
            return []
        return [root.val] + [
            right if right is not None else left
            for left, right in zip_longest(
                self.rightSideView(root.left),
                self.rightSideView(root.right),
                fillvalue=None,
            )
        ]
