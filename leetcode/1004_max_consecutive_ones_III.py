# 1004. Max Consecutive Ones III
# https://leetcode.com/problems/max-consecutive-ones-iii/
# Idea: sliding window [i, j] with k as the remaining flip budget. Look at the next
#       element nums[j+1]: if it's a 1, extend the window. If it's a 0 and there are
#       flips left, spend one and extend. Otherwise, shrink from the left: skip past
#       the 1s until the first 0 in the window, drop it too, and get that flip back.
#       Track the longest window length j - i + 1 as you go.
# Learnt: my first version spent a flip on nums[0] before the loop even when k = 0,
#       so the window held a 0 it couldn't afford and never dropped it. It also
#       returned 0 for a single-element array, because the loop never ran. Fix:
#       start with an EMPTY window (j = -1) so the loop treats the first element like
#       every other one. Avoid special-casing the start of a window.
#       Faster trick (NumPy): only the zeros matter. List the zero indices, add -1
#       and n as walls, and the best window flips k zeros that are next to each other
#       in that list. Its length = (wall after the group) - (wall before it) - 1, so
#       compute boundaries[k+1:] - boundaries[:-k-1] - 1 and take the max. Same O(n),
#       but the loops run in C instead of Python.
# Time: O(n)   Space: O(1)

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i = 0
        j = -1
        longest = 0
        while (j <  len(nums) - 1):
            if (nums[j + 1] == 1):
                j += 1
            elif ((k > 0) and (nums[j + 1] == 0)):
                k -= 1
                j += 1
            else:
                while((nums[i] == 1) and (k <= 0)):
                    i += 1
                i += 1
                k += 1
            if ( j - i + 1 > longest):
                longest = j - i + 1
        return longest
