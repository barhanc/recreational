"""
Given n pairs of parentheses, write a function to generate all combinations of well-formed
parentheses.
"""


class Solution:
    def generateParenthesis(self, n: int, s: str = "", i: int = 0) -> list[str]:
        if len(s) == 2 * n:
            return [s] if i == 0 else []
        if 0 < i < n:
            return self.generateParenthesis(n, s + "(", i + 1) + self.generateParenthesis(n, s + ")", i - 1)
        if i == 0:
            return self.generateParenthesis(n, s + "(", i + 1)
        if i >= n:
            return self.generateParenthesis(n, s + ")", i - 1)
