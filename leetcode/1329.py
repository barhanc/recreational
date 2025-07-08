"""
A matrix diagonal is a diagonal line of cells starting from some cell in either the topmost row or
leftmost column and going in the bottom-right direction until reaching the matrix's end. For
example, the matrix diagonal starting from mat[2][0], where mat is a 6 x 3 matrix, includes cells
mat[2][0], mat[3][1], and mat[4][2].

Given an m x n matrix mat of integers, sort each matrix diagonal in ascending order and return the
resulting matrix.
"""


class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        nrow, ncol = len(mat), len(mat[0])
        res = [[None for _ in range(ncol)] for _ in range(nrow)]

        for c in range(ncol):
            diag = sorted(mat[i][c + i] for i in range(min(nrow, ncol - c)))
            for i in range(min(nrow, ncol - c)):
                res[i][c + i] = diag[i]

        for r in range(nrow):
            diag = sorted(mat[r + i][i] for i in range(min(ncol, nrow - r)))
            for i in range(min(ncol, nrow - r)):
                res[r + i][i] = diag[i]

        return res
