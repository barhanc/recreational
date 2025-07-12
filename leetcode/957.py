"""
There are 8 prison cells in a row and each cell is either occupied or vacant.

Each day, whether the cell is occupied or vacant changes according to the following rules:

If a cell has two adjacent neighbors that are both occupied or both vacant, then the cell becomes
occupied. Otherwise, it becomes vacant. Note that because the prison is a row, the first and the
last cells in the row can't have two adjacent neighbors.

You are given an integer array cells where cells[i] == 1 if the ith cell is occupied and cells[i] ==
0 if the ith cell is vacant, and you are given an integer n.

Return the state of the prison after n days (i.e., n such changes described above).
"""

from collections import defaultdict


class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        # NOTE: Since there are only 2**8 possible cells configurations therefore for large n > 2**8
        #       there must be a cycle.

        t = 0
        seen = defaultdict(lambda: None)
        cells = tuple(cells)

        while not seen[cells] and t < n:
            seen[cells] = t
            cells = tuple(
                1 if 1 <= i < len(cells) - 1 and cells[i - 1] == cells[i + 1] else 0 for i in range(len(cells))
            )
            t += 1

        if t < n:
            for _ in range((n - t) % (t - seen[cells])):
                cells = tuple(
                    1 if 1 <= i < len(cells) - 1 and cells[i - 1] == cells[i + 1] else 0 for i in range(len(cells))
                )

        return cells
