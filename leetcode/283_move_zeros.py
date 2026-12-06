# 283. Move Zeroes
# https://leetcode.com/problems/move-zeroes/
# Idea: once all non-zero numbers are packed at the front in their original order, every
#       position after them must be 0. So use a pointer `end` that marks where the next
#       non-zero goes. Go through nums, copy each non-zero to nums[end] and do end += 1.
#       Then fill nums[end:] with zeros.
# Note: order is kept because non-zeros are copied in the same order they're read, and
#       end <= i always, so nothing is overwritten before it's read.
# Time: O(n)   Space: O(1), in place
# Learnt: can be done in one pass by swapping instead of copying:
#       if nums[i] != 0: nums[end], nums[i] = nums[i], nums[end]; end += 1
#       Zeros get pushed back by the swaps, so the second loop isn't needed.

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        end = 0
        for i in range(len(nums)):
            if (nums[i] != 0):
                nums[end] = nums[i]
                end += 1
        for j in range(end, len(nums)):
            nums[j] = 0