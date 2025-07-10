"""
You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel
times as directed edges times[i] = (ui, vi, wi), where ui is the source node, vi is the target node,
and wi is the time it takes for a signal to travel from source to target.

We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to
receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.
"""

import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        G = {u: {} for u in range(1, n + 1)}
        for u, v, w in times:
            G[u][v] = w

        dist = {u: float("inf") for u in range(1, n + 1)}
        todo = []

        dist[k] = 0
        heapq.heappush(todo, (dist[k], k))

        while todo:
            d, u = heapq.heappop(todo)
            if d != dist[u]:
                continue

            for v in G[u]:
                if dist[u] + G[u][v] < dist[v]:
                    dist[v] = dist[u] + G[u][v]
                    heapq.heappush(todo, (dist[v], v))

        ans = max(dist.values())
        return ans if ans < float("inf") else -1
