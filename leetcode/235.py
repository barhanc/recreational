"""
Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in
the BST.

According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two
nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to
be a descendant of itself).”
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        todo = [root]
        parent = {root: None}

        while todo:
            root = todo.pop()
            if root.left:
                todo.append(root.left)
                parent[root.left] = root
            if root.right:
                todo.append(root.right)
                parent[root.right] = root

        path_p = []
        while p:
            path_p.append(p)
            p = parent[p]

        path_q = []
        while q:
            path_q.append(q)
            q = parent[q]

        path_p = path_p[::-1]
        path_q = path_q[::-1]

        for (root, _), (node_p, node_q) in pairwise(zip_longest(path_p, path_q, fillvalue=None)):
            if node_p is not node_q:
                return root

        return None
