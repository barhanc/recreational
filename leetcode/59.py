"""
Given a positive integer n, generate an n x n matrix filled with elements from 1 to n**2 in spiral
order.
"""


class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        A = {r + c * 1j: None for r in range(n) for c in range(n)}
        A[0 + 0j] = 1
        z, dz = 0, 1j

        for _ in range(n**2 - 1):
            dz = dz if (z + dz) in A and not A[z + dz] else dz * (-1j)
            A[z + dz], z = A[z] + 1, z + dz

        return [[A[r + c * 1j] for c in range(n)] for r in range(n)]
