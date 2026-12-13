# 1657. Determine if Two Strings Are Close
# https://leetcode.com/problems/determine-if-two-strings-are-close/
# Idea: Operation 1 (swap any two chars) means order doesn't matter, only how many
#       of each letter. Operation 2 (swap two letters everywhere) means the counts
#       can move between letters, but the counts themselves stay the same. So two
#       words are close if:
#       1. they use the same set of letters (op 2 can't create a new letter, so
#          "aa" vs "bb" -> False), and
#       2. their counts match once SORTED, ignoring which letter has which count.
#       Counter(word) gives the letter -> count dict. Compare set(c1) == set(c2) and
#       sorted(c1.values()) == sorted(c2.values()).
# Note: don't compare counts letter by letter. That's an anagram check, which op 1
#       alone covers. "aab" vs "abb": a=2 vs 1 per letter, but sorted counts [1,2]
#       match, so True (swap a and b with op 2).
# Learnt: faster version: return False right away if the lengths differ. Then loop
#       over the 26 letters: if (c in word1) != (c in word2), the letter is in only
#       one word, so return False. Otherwise record word.count(c). str.count and
#       "in" are simple C scans with no hashing, so 26 scans beat Counter's n dict
#       updates, and the early exits skip most of the work on False cases.
#       Walrus operator := stores a value and uses it in the same expression.
# Time: O(n)   Space: O(1) (at most 26 letters and counts)

from collections import Counter
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        c1, c2 = Counter(word1) , Counter(word2)
        return set(c1) == set(c2) and ((sorted(c1.values())) == (sorted(c2.values())))