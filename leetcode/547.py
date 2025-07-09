"""
There are n cities. Some of them are connected, while some are not. If city a is connected directly
with city b, and city b is connected directly with city c, then city a is connected indirectly with
city c.

A province is a group of directly or indirectly connected cities and no other cities outside of the
group.

You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city and the jth
city are directly connected, and isConnected[i][j] = 0 otherwise.

Return the total number of provinces.
"""

from collections import defaultdict, deque


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        provinces = 0

        seen = defaultdict(lambda: False)

        for i in range(n):
            if seen[i]:
                continue

            todo = deque()

            seen[i] = True
            todo.append(i)

            while todo:
                i = todo.popleft()
                for j in range(n):
                    if not seen[j] and isConnected[i][j]:
                        seen[j] = True
                        todo.append(j)

            provinces += 1

        return provinces
