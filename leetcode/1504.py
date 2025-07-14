"""
Given an m x n binary matrix mat, return the number of submatrices that have all ones.
"""


class Solution:
    def numSubmat(self, mat: list[list[int]]) -> int:
        nrow, ncol = len(mat), len(mat[0])

        # For every cell `(r, c)` in the matrix compute the "height" (or the sum) of the 1s column
        # above this cell. This can be done in a DP fashion by simply noting that for a given column
        # `c` this sum `csum` is given by `csum[r][c] = 1 + csum[r - 1][c] if mat[r][c] == 1 else 0`
        csum = [[0 for _ in range(ncol)] for _ in range(nrow)]
        for c in range(ncol):
            csum[0][c] = mat[0][c]
        for r in range(1, nrow):
            for c in range(ncol):
                csum[r][c] = 1 + csum[r - 1][c] if mat[r][c] == 1 else 0

        # Now, for every cell `(r, c)` we compute the number of submatrices containing only 1s with
        # this cell being the lower right corner.
        ans = 0
        for r in range(nrow):
            for c in range(ncol):
                k, m = c, csum[r][c]
                while k >= 0 and csum[r][k] > 0:
                    m = min(m, csum[r][k])
                    k -= 1
                    ans += m

        return ans
