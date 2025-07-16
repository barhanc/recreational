"""
Given the root of a binary tree with unique values and the values of two different nodes of the tree
x and y, return true if the nodes corresponding to the values x and y in the tree are cousins, or
false otherwise.

Two nodes of a binary tree are cousins if they have the same depth with different parents.

Note that in a binary tree, the root node is at the depth 0, and children of each depth k node are
at the depth k + 1.
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional


class Solution:
    def isCousins(self, root: Optional[TreeNode], x: int, y: int) -> bool:

        todo = [(root, None, 0)]
        candidates = []

        while todo:
            root, parent, d = todo.pop()
            if root.val == x or root.val == y:
                candidates.append((parent, d))
            if root.right:
                todo.append((root.right, root, d + 1))
            if root.left:
                todo.append((root.left, root, d + 1))

        (p1, d1), (p2, d2) = candidates

        return d1 == d2 and not (p1 is p2)
