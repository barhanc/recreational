"""
You are given a list of songs where the ith song has a duration of time[i] seconds.

Return the number of pairs of songs for which their total duration in seconds is divisible by 60.
Formally, we want the number of indices i, j such that i < j with (time[i] + time[j]) % 60 == 0.
"""
from bisect import bisect
from collections import Counter

class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        time = [t % 60 for t in time]
        counter = Counter(time)
        time = sorted(set(time))

        ans = 0
        for i, t in enumerate(time):
            j = bisect(time, (60 - t) % 60, lo=i + 1) - 1
            if time[j] == (60 - t) % 60:
                if time[i] == time[j]:
                    ans += (counter[time[i]] * (counter[time[j]] - 1)) // 2
                else:
                    ans += counter[time[i]] * counter[time[j]]

        return ans
