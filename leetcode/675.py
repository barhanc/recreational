"""
You are asked to cut off all the trees in a forest for a golf event. The forest is represented as an
m x n matrix. In this matrix:

* 0 means the cell cannot be walked through.

* 1 represents an empty cell that can be walked through.

* A number greater than 1 represents a tree in a cell that can be walked through, and this number is
  the tree's height.

In one step, you can walk in any of the four directions: north, east, south, and west. If you are
standing in a cell with a tree, you can choose whether to cut it off.

You must cut off the trees in order from shortest to tallest. When you cut off a tree, the value at
its cell becomes 1 (an empty cell).

Starting from the point (0, 0), return the minimum steps you need to walk to cut off all the trees.
If you cannot cut off all the trees, return -1.

Note: The input is generated such that no two trees have the same height, and there is at least one
tree needs to be cut off.
"""

from queue import deque
from collections import defaultdict
from itertools import pairwise


class Solution:
    def cutOffTree(self, forest: list[list[int]]) -> int:
        nrow, ncol = len(forest), len(forest[0])

        def dist(s: tuple[int, int], t: tuple[int, int]):
            todo = deque()
            seen = defaultdict(lambda: False)
            dist = defaultdict(lambda: +float("inf"))

            todo.append(s)
            seen[s] = True
            dist[s] = 0

            while todo:
                r, c = todo.popleft()

                if (r, c) == t:
                    return dist[t]

                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if not seen[nr, nc] and 0 <= nr < nrow and 0 <= nc < ncol and forest[nr][nc] >= 1:
                        todo.append((nr, nc))
                        seen[nr, nc] = True
                        dist[nr, nc] = dist[r, c] + 1

            return dist[t]

        trees = [(forest[r][c], (r, c)) for r in range(nrow) for c in range(ncol) if forest[r][c] > 1]
        trees = [(r, c) for _, (r, c) in sorted(trees)]

        ans = sum(dist(s, t) for s, t in pairwise([(0, 0)] + trees))
        return ans if ans < float("inf") else -1
