# 724. Find Pivot Index
# https://leetcode.com/problems/find-pivot-index/
# Idea: picture two prefix-sum arrays, both including index i:
#         L[i] = nums[0] + ... + nums[i]          (sum from the left)
#         R[i] = nums[i] + ... + nums[n-1]        (sum from the right)
#       Both contain nums[i], so L[i] == R[i] exactly when (sum left of i) == (sum right
#       of i). The first index where they match is the pivot.
#       No arrays needed: before updating, `left` holds the sum of everything before i,
#       so R[i] = total - left. Then left += nums[i] turns it into L[i]. Compare the two.
# Note: the order is strict. R[i] must be computed before adding nums[i] to left,
#       otherwise R[i] would leave out nums[i] and compare the wrong sums.
#       Scanning left to right means the first match is the leftmost pivot.
# Time: O(n)   Space: O(1)

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        for i in range(len(nums)):
            right = total - left
            left += nums[i]
            if (left == right):
                return i
        return -1