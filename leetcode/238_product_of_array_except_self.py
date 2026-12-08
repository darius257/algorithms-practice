# 238. Product of Array Except Self
# https://leetcode.com/problems/product-of-array-except-self/
# Idea: answer[i] = (product of everything before i) * (product of everything after i).
#       Start ans as all 1s, since multiplying by 1 changes nothing.
#       Pass 1 (left to right): `prefix` holds the product of nums[0..i-1]. Store it in
#       ans[i], then do prefix *= nums[i], because prefix[i+1] = prefix[i] * nums[i].
#       Pass 2 (right to left): `suffix` holds the product of nums[i+1..n-1]. Multiply it
#       into ans[i], which already holds the prefix, then do suffix *= nums[i].
# Note: in both passes, use the running product BEFORE multiplying in nums[i], so that
#       nums[i] itself is left out. No division is needed, so zeros in nums aren't a problem.
# Time: O(n)   Space: O(1) extra (the output list doesn't count)

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1] * n
        prefix = 1
        suffix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]
        for i in range(n - 1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]
        return ans
