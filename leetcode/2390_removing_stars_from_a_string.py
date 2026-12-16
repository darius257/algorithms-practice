# 2390. Removing Stars From a String
# https://leetcode.com/problems/removing-stars-from-a-string/
# Idea: use a stack. Go through s: push each non-star character, and on a '*' pop the
#       top. The top of the stack is always the closest non-star character still to the
#       left, which is exactly the one each star removes. What's left in the stack is
#       the answer, so return ''.join(stack).
# Note: pop() never runs on an empty stack, because the problem guarantees every star
#       has a character to remove.
# Learnt: a Python list works as a stack. append() and pop() at the END are O(1),
#       unlike pop(0), which is O(n). Building a list and joining once is also better
#       than repeated string concatenation, because strings are immutable and each +=
#       can copy the whole string.
# Time: O(n)   Space: O(n)

class Solution:
    def removeStars(self, s: str) -> str:
        stack = []
        for i in s:
            if (i == '*'):
                stack.pop()
            else:
                stack.append(i)
        return ''.join(stack)
