# 1456. Maximum Number of Vowels in a Substring of Given Length
# https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/
# Idea: sliding window of fixed size k. Count the vowels in the first k characters,
#       then slide the window one step at a time: the new char s[i] enters, and the
#       old char s[i-k] leaves. Only update the count when exactly one of them is a
#       vowel (both vowels or neither means no change). Track the max as you go.
# Learnt: the algorithm was already optimal, but constant factors matter in Python.
#       .lower() builds a new string on every call (and the input is already
#       lowercase), and repeating the same "in vowels" checks across the if/elif
#       chain wastes work. Use a set instead of a list for O(1) lookups, and
#       cur += (s[i] in vowels) - (s[i-k] in vowels) replaces all the branches,
#       because bools subtract to +1, 0 or -1.
# Time: O(n)   Space: O(1)

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        cur = 0
        vowels = ["a", "e", "i", "o", "u"]
        for i in s[:k]:
            if (i.lower() in vowels):
                cur += 1
        curMax = cur
        for i in range(k, len(s)):
            if ((s[i].lower() in vowels) and (s[i-k].lower() in vowels)):
                continue
            elif((s[i].lower() in vowels) and (s[i-k].lower() not in vowels)):
                cur += 1
                if (cur > curMax):
                    curMax = cur
            elif((s[i].lower() not in vowels) and (s[i-k] in vowels)):
                cur -= 1
        return curMax
