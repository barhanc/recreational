"""
You are given a string s. We want to partition the string into as many parts as possible so that
each letter appears in at most one part. For example, the string "ababcc" can be partitioned into
["abab", "cc"], but partitions such as ["aba", "bcc"] or ["ab", "ab", "cc"] are invalid.

Note that the partition is done so that after concatenating all the parts in order, the resultant
string should be s.

Return a list of integers representing the size of these parts.
"""


class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        interval = {}
        for i, ch in enumerate(s):
            if ch not in interval:
                interval[ch] = [i, i]
            else:
                interval[ch][1] = i

        parts = []
        (x, y), *intervals = sorted(interval.values())

        for a, b in intervals:
            if a < y:
                y = max(y, b)
            else:
                parts.append((x, y))
                x, y = a, b
        parts.append((x, y))

        return [b - a + 1 for a, b in parts]
