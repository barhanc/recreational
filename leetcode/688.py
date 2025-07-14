"""
On an n x n chessboard, a knight starts at the cell (row, column) and attempts to make exactly k
moves. The rows and columns are 0-indexed, so the top-left cell is (0, 0), and the bottom-right cell
is (n - 1, n - 1).

A chess knight has eight possible moves it can make, as illustrated below. Each move is two cells in
a cardinal direction, then one cell in an orthogonal direction.
"""

from functools import cache


class Solution:
    moves = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))

    @cache
    def knightProbability(self, n: int, k: int, r: int, c: int) -> float:
        if k == 0:
            return 1.0 if 0 <= r < n and 0 <= c < n else 0.0

        return sum(
            self.knightProbability(n, k - 1, r + dr, c + dc) * 0.125
            for dr, dc in self.moves
            if 0 <= r + dr < n and 0 <= c + dc < n
        )
