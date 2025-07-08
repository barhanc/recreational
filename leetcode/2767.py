"""
Given a binary string s, partition the string into one or more substrings such that each substring
is beautiful.

A string is beautiful if:

* It doesn't contain leading zeros.

* It's the binary representation of a number that is a power of 5.

Return the minimum number of substrings in such partition. If it is impossible to partition the
string s into beautiful substrings, return -1.

A substring is a contiguous sequence of characters in a string.
"""

from functools import cache


class Solution:
    def isBeautiful(self, s: str):
        return s != "" and not s.startswith("0") and 15625 % int(s, 2) == 0

    def minimumBeautifulSubstrings(self, s: str) -> int:

        @cache
        def f(s: str, i: int = 0) -> int:
            if len(s) == i:
                return 1 if self.isBeautiful(s) else float("inf")

            if self.isBeautiful(s[:i]):
                return min(1 + f(s[i:], i=0), f(s, i + 1))

            return f(s, i + 1)

        ans = f(s)
        return ans if ans < float("inf") else -1
