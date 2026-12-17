# 394. Decode String
# https://leetcode.com/problems/decode-string/
# Idea: stack of saved states. curr is the string being built at the current bracket level,
#       and num is the repeat count being read.
#         digit -> num = num * 10 + int(i)   (handles multi-digit counts like 10, 100)
#         '['   -> push (curr, num) to save the outer level, then reset both to start
#                  fresh inside the brackets
#         ']'   -> pop (prev, k) and set curr = prev + curr * k   (outer string + inner
#                  string repeated k times)
#         letter -> curr += i   (letters inside or outside brackets go to the same place)
#       At the end the stack is empty and curr is the fully decoded string.
# Time: roughly O(decoded length x nesting depth), since each ']' rebuilds that level's
#       string   Space: O(decoded length)

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr = ""
        num = 0
        for i in s:
            if i.isdigit():
                num = num * 10 + int(i)
            elif (i == '['):
                stack.append((curr, num))
                curr = ""
                num = 0
            elif (i == ']'):
                prev, k = stack.pop()
                curr = prev + curr * k
            else:
                curr += i
        return curr
