"""
Given the coordinates of two rectilinear rectangles in a 2D plane, return the total area covered by
the two rectangles.

The first rectangle is defined by its bottom-left corner (ax1, ay1) and its top-right corner (ax2,
ay2).

The second rectangle is defined by its bottom-left corner (bx1, by1) and its top-right corner (bx2,
by2).
"""


class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        area = (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1)

        if ax1 <= bx1:
            if bx1 <= ax2:
                w = min(bx2, ax2) - bx1
            else:
                w = 0
        else:
            if ax1 <= bx2:
                w = min(ax2, bx2) - ax1
            else:
                w = 0

        if ay1 <= by1:
            if by1 <= ay2:
                h = min(by2, ay2) - by1
            else:
                h = 0
        else:
            if ay1 <= by2:
                h = min(ay2, by2) - ay1
            else:
                h = 0

        area -= w * h
        return area
