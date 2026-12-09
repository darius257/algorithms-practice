# 1679. Max Number of K-Sum Pairs
# https://leetcode.com/problems/max-number-of-k-sum-pairs/
# Idea: one pass with a dict of numbers still waiting for a partner (value -> count).
#       For each x, its partner must be k - x. If k - x is waiting (count >= 1), pair
#       them: decrement its count and do count += 1. Otherwise add x to the waiting
#       dict. A number is either paired straight away or added to wait, so it can never
#       be used twice, and x == k - x needs no special case.
# Learnt: Counter alternative: c = Counter(nums). For each x < k - x, add
#         min(c[x], c[k - x]); if k is even, add c[k // 2] // 2. A Counter returns 0 for
#         missing keys. It's faster with many duplicates because Counter loops in C,
#         and fewer Python-level iterations often beats fewer passes.
#         Alt: sort + two pointers, O(n log n).
# Time: O(n)   Space: O(n)

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        count = 0
        dict = {}
        for i in nums:
            if (dict.get(k-i, 0) >= 1):
                dict[k-i] -= 1
                count += 1
                continue
            else:
                dict[i] = dict.get(i, 0) + 1
        return count
