# 1207. Unique Number of Occurrences
# https://leetcode.com/problems/unique-number-of-occurrences/
# Idea: count how often each distinct value appears, using a dict (value -> count).
#       Then check whether all the counts are different: put them in a set, which removes
#       duplicates. If the set is the same size as the list of counts, no two values
#       share a count.
# Time: O(n)   Space: O(n)

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dictcount = {}
        for i in arr:
            if (i not in dictcount):
                dictcount[i] = 1
            else:
                dictcount[i] += 1
        count = dictcount.values()
        return len(count) == len(set(count))
