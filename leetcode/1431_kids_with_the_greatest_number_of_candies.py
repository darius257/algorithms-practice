# 1431. Kids With the Greatest Number of Candies
# https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/
# Idea: find the current maximum once with max(candies). For each kid, check whether
#       their candies + extraCandies is at least that maximum, and append True or False.
# Time: O(n)   Space: O(n) for the result list, O(1) extra
# Learnt: can be written as a one-liner with a list comprehension:
#       return [c + extraCandies >= x for c in candies]

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        x = max(candies)
        results = []
        for i in candies:
            if ((i + extraCandies) >= x):
                results.append(True)
            else:
                results.append(False)
        return results
        