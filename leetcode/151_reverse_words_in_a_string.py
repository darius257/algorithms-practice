# 151. Reverse Words in a String
# https://leetcode.com/problems/reverse-words-in-a-string/
# Idea: leading, trailing and repeated spaces don't matter, so the problem is really just
#       reversing a list of words. Split into words (ignoring spaces), reverse the list,
#       then join with a single " ".
# Time: O(n)   Space: O(n)

class Solution:
    def reverseWords(self, s: str) -> str:
        x = s.split()
        x.reverse()
        return " ".join(x)