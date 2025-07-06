"""
Given the root of a binary tree, return the maximum width of the given tree.

The maximum width of a tree is the maximum width among all levels.

The width of one level is defined as the length between the end-nodes (the leftmost and rightmost
non-null nodes), where the null nodes between the end-nodes that would be present in a complete
binary tree extending down to that level are also counted into the length calculation.

It is guaranteed that the answer will in the range of a 32-bit signed integer.
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional
from itertools import zip_longest as zip


class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def levels(root: Optional[TreeNode], v: int = 1) -> list[list[int]]:
            if root.left and root.right:
                levels_left = levels(root.left, 2 * v - 1)
                levels_right = levels(root.right, 2 * v)
                return [[v]] + [l + r for l, r in zip(levels_left, levels_right, fillvalue=[])]
            if root.left:
                return [[v]] + levels(root.left, 2 * v - 1)
            if root.right:
                return [[v]] + levels(root.right, 2 * v)
            return [[v]]

        return max(level[-1] - level[0] + 1 for level in levels(root))
