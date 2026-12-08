# 11. Container With Most Water
# https://leetcode.com/problems/container-with-most-water/
# Idea: two pointers starting at both ends (widest possible container). Area =
#       min(height[i], height[j]) * (j - i). Compare with max and keep the larger.
#       Then move the SHORTER line inwards, because it is what limits the area.
#       Keeping it can't help, and moving the taller line might find a larger area.
# Note: why dropping the shorter line is safe: pair it with any line closer in, and the
#       width shrinks while the height is still capped by that same short line. So its
#       best container has already been counted. If the heights are equal, moving either
#       is fine. Each step discards one line, so the pointers meet after n - 1 steps.
# Time: O(n)   Space: O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        max = 0
        i = 0
        j = len(height) - 1
        while (i < j):
            currentheight = min(height[i], height[j])
            currentwater = currentheight * (j - i)
            if (currentwater > max):
                max = currentwater
            if (height[i] < height[j]):
                i += 1
            else:
                j -= 1
        return max
