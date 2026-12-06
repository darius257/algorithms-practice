# 392. Is Subsequence
# https://leetcode.com/problems/is-subsequence/
# Idea: ptr points to the next character of s that still needs matching. Go through t once,
#       and whenever t's character equals s[ptr], do ptr += 1. ptr only moves forward after
#       s[ptr] is matched, so s[ptr + 1] can only match later in t, which keeps the order.
#       If ptr >= len(s), every character of s was matched in order, so s is a subsequence.
# Note: matching greedily (taking the earliest match in t) is always safe, because it
#       leaves the most of t for the remaining characters. The ptr >= len(s) check is also
#       needed after the loop, for when the last match is on t's last character, or s is "".
# Time: O(len(t))   Space: O(1)
# TODO: follow-up (many s, same t): store the indices of each char in t, then binary search
#       for the next index > current position per character of s.

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        ptr = 0
        for i in t:
            if (ptr >= len(s)):
                return True
            if (i == s[ptr]):
                ptr += 1
        if (ptr >= len(s)):
            return True
        return False