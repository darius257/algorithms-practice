# 643. Maximum Average Subarray I
# https://leetcode.com/problems/maximum-average-subarray-i/
# Idea: sliding window of size k. Sum the first k numbers once. Then, instead of
#       re-adding k numbers for every window, slide by one: subtract the element leaving
#       (nums[j - k]) and add the element entering (nums[j]). This is the same rolling
#       update Rabin-Karp uses for its window, but here we keep the larger average instead
#       of checking for a match.
# Note: since k is fixed, the window with the largest sum also has the largest average.
#       So track the largest current sum instead and divide by k once at the end (fewer divisions,
#       no float comparisons).
# Time: O(n)   Space: O(1)

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum = 0
        for i in range(k):
            sum += nums[i]
        CurrentMaxSum = sum
        for j in range(k, len(nums)):
            sum = sum - nums[j - k] + nums[j]
            if (sum > CurrentMaxSum):
                CurrentMaxSum = sum
        return CurrentMaxSum / k
        