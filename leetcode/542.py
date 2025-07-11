"""
Given an m x n binary matrix mat, return the distance of the nearest 0 for each cell.

The distance between two cells sharing a common edge is 1.
"""

from collections import deque


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        nrow, ncol = len(mat), len(mat[0])

        seen = [[False for _ in range(ncol)] for _ in range(nrow)]
        dist = [[float("inf") for _ in range(ncol)] for _ in range(nrow)]
        todo = deque()

        for r in range(nrow):
            for c in range(ncol):
                if mat[r][c] == 0:
                    seen[r][c] = True
                    dist[r][c] = 0
                    todo.append((r, c))

        while todo:
            r, c = todo.popleft()
            for dr, dc in ((0, 1), (0, -1), (-1, 0), (1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < nrow and 0 <= nc < ncol and not seen[nr][nc]:
                    dist[nr][nc] = dist[r][c] + 1
                    seen[nr][nc] = True
                    todo.append((nr, nc))

        return dist
