"""
Given two vectors, represented as lists X and Y, return the Pearson Correlation Coefficient.
"""

from math import sqrt


def corr(xs: list[int], ys: list[int]) -> float:
    assert (n := len(xs)) == len(ys)
    m_x = sum(xs) / n
    m_y = sum(ys) / n
    cov = sum((x - m_x) * (y - m_y) for x, y in zip(xs, ys))
    s_x = sqrt(sum((x - m_x) ** 2 for x in xs))
    s_y = sqrt(sum((y - m_y) ** 2 for y in ys))

    return cov / (s_x * s_y)
