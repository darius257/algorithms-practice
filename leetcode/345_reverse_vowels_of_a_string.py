# 345. Reverse Vowels of a String
# https://leetcode.com/problems/reverse-vowels-of-a-string/
# Idea: two pointers, like the partition step in quicksort, but each pointer stops at a
#       vowel instead of comparing against a pivot. left moves right until it hits a vowel,
#       then right moves left until it hits a vowel. Swap the two and move both inwards.
#       Stop when the pointers meet (left >= right), meaning the whole string has been
#       covered from both ends.
# Note: Python strings are immutable, so convert to a list, swap in place, and use
#       ''.join() at the end. Use .lower() so one vowel list covers both cases.
# Time: O(n)   Space: O(n) for the list copy

class Solution:
    def reverseVowels(self, s: str) -> str:
        x = list(s)
        vowel = ["a", "e", "i", "o", "u"]
        left = 0
        right = len(s) - 1
        while (left < right):
            while ((left < right) and (x[left].lower() not in vowel)):
                left += 1
            while ((right > left) and (x[right].lower() not in vowel)):
                right -= 1
            x[left], x[right] = x[right], x[left]
            left += 1
            right -= 1
        return ''.join(x)
        