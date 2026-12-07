# 1732. Find the Highest Altitude
# https://leetcode.com/problems/find-the-highest-altitude/
# Idea: the biker starts at altitude 0, so the highest altitude so far starts at 0.
#       CumAlti tracks the current altitude by adding each gain in order (a running /
#       prefix sum). After each step, update max if the current altitude is higher.
# Note: starting max at 0 (not at the first altitude) matters, because the starting point
#       counts. If every gain keeps the biker below 0, the answer is 0, as in Example 2.
# Time: O(n)   Space: O(1)

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max = 0
        CumAlti = 0
        for i in range(len(gain)):
            CumAlti += gain[i]
            if (CumAlti > max):
                max = CumAlti
        return max
        