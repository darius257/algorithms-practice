# 334. Increasing Triplet Subsequence
# https://leetcode.com/problems/increasing-triplet-subsequence/
# Idea: greedy, one pass. Keep two candidates as SMALL as possible:
#       first  = smallest value seen so far
#       second = smallest value seen so far that has something smaller before it
#       For each x: if x <= first, it's the new first. Else if x <= second, it's a
#       better (smaller) middle, so it becomes second. Else x > second, which means
#       a triplet exists, so return True.
# Note: first can be updated to a value that comes AFTER second, e.g. [2,1,5,0,4,6]
#       gives first=0, second=5. That's fine: second only records that SOME smaller
#       value came before it, and that stays true. So x > second still proves a
#       real triplet. Use <= (not <) so equal values never move up a level, which
#       keeps the triplet strictly increasing ([1,1,2] -> False).
# Learnt: Mirror version: scan reversed(nums) and keep the two LARGEST candidates.
#       Same O(n), not faster; reversed() is a lazy iterator, so it makes no copy.
# Time: O(n)   Space: O(1)

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = second = float('inf')
        for x in nums:
            if x <= first:
                first = x
            elif x <= second:
                second = x
            else:
                return True
        return False
