"""
Given two numbers, hour and minutes, return the smaller angle (in degrees) formed between the hour
and the minute hand.

Answers within 10-5 of the actual value will be accepted as correct.
"""


class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        angle_h = 30 * (hour % 12) + 0.5 * minutes
        angle_m = 6 * minutes
        angle = abs(angle_m - angle_h)
        return min(angle, 360 - angle)
