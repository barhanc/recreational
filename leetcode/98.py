"""
Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

- The left subtree of a node contains only nodes with keys less than the node's key.

- The right subtree of a node contains only nodes with keys greater than the node's key.

- Both the left and right subtrees must also be binary search trees.
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from math import inf
from typing import Optional


class Solution:
    def isValidBST(self, root: Optional[TreeNode], m: int = -inf, M: int = +inf) -> bool:
        if not root:
            return True

        if not (m < root.val < M):
            return False

        return self.isValidBST(root.left, m, root.val) and self.isValidBST(root.right, root.val, M)
