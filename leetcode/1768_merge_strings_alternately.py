# 1768. Merge Strings Alternately
# https://leetcode.com/problems/merge-strings-alternately/
# Idea: walk through word1 with index i, adding word1[i] then word2[i] (if it exists); after the loop, add whatever is left of word2.
# Time: O(n + m)   Space: O(n + m)

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        merged = ""
        while (i < len(word1)):
            merged += word1[i]
            if i < len(word2):
                merged += word2[i]
            i += 1
        if i < len(word2):
            merged += word2[i:]
        return merged