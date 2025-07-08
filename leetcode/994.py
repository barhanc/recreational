"""
You are given an m x n grid where each cell can have one of three values:

* 0 representing an empty cell,
* 1 representing a fresh orange, or
* 2 representing a rotten orange.

Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is
impossible, return -1.
"""

from collections import defaultdict, deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        nrow, ncol = len(grid), len(grid[0])

        if not any(grid[r][c] == 1 for r in range(nrow) for c in range(ncol)):
            return 0

        seen = defaultdict(lambda: False)
        dist = defaultdict(lambda: float("inf"))
        todo = deque()

        for r in range(nrow):
            for c in range(ncol):
                if grid[r][c] == 2:
                    seen[r, c] = True
                    dist[r, c] = 0
                    todo.append((r, c))

        while todo:
            r, c = todo.popleft()

            for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nr, nc = r + dr, c + dc

                if not seen[nr, nc] and 0 <= nr < nrow and 0 <= nc < ncol and grid[nr][nc] > 0:
                    seen[nr, nc] = True
                    dist[nr, nc] = dist[r, c] + 1
                    todo.append((nr, nc))

        ans = max(dist[r, c] for r in range(nrow) for c in range(ncol) if grid[r][c] == 1)
        return ans if ans < float("inf") else -1
