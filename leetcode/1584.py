"""
You are given an array points representing integer coordinates of some points on a 2D-plane, where
points[i] = [xi, yi].

The cost of connecting two points [xi, yi] and [xj, yj] is the manhattan distance between them: |xi
- xj| + |yi - yj|, where |val| denotes the absolute value of val.

Return the minimum cost to make all points connected. All points are connected if there is exactly
one simple path between any two points.
"""

import heapq


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        This solution is O(E log V) which is more efficient if the graph is sparse. Note however
        that the maximum number of vertices in `todo` priority queue can be on the order of O(E) and
        we remove multiple times the already processed vertex (this is what the condition `c !=
        cost[u]` is for).
        """
        n = len(points)
        total_cost = 0

        todo = []
        cost = [float("inf") for _ in range(n)]

        cost[0] = 0
        heapq.heappush(todo, (cost[0], 0))

        while todo:
            c, u = heapq.heappop(todo)
            if c != cost[u]:
                continue

            total_cost += cost[u]
            xu, yu = points[u]

            for v in range(n):
                xv, yv = points[v]
                if (alt := abs(xv - xu) + abs(yv - yu)) < cost[v]:
                    cost[v] = alt
                    heapq.heappush(todo, (cost[v], v))

        return total_cost


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        This solution is O(V**2) which is more efficient if the graph is dense. Let's note here that
        it is impossible to add a vertex `v` to the set `todo` after it has been removed from `todo`
        as the vertex with minimum cost. This is because after removal, the `cost[v]` value is
        optimal and afterwards the condition `alt < cost[v]` is always `False`.
        """
        n = len(points)
        total_cost = 0

        todo = set()
        cost = [float("inf") for _ in range(n)]

        cost[0] = 0
        todo.add(0)

        while todo:
            u = min(todo, key=lambda v: cost[v])
            todo.remove(u)

            total_cost += cost[u]
            xu, yu = points[u]

            for v in range(n):
                xv, yv = points[v]
                if (alt := abs(xv - xu) + abs(yv - yu)) < cost[v]:
                    cost[v] = alt
                    todo.add(v)

        return total_cost
