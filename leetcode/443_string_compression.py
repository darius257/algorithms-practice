# 443. String Compression
# https://leetcode.com/problems/string-compression/
# Idea: two pointers in one pass. read scans chars, write marks where the next
#       compressed char goes. cnt (starting at 1) counts the current group. If
#       chars[read + 1] is the same as chars[read], cnt += 1. Otherwise the group ends
#       at read: write chars[read], then if cnt > 1 write each digit of str(cnt)
#       (12 -> "1", "2"), then reset cnt = 1. Return write, the new length.
# Note: the check is "read + 1 < n and chars[read+1] == chars[read]". Because `and`
#       stops early, read + 1 is never read when it's out of range, and being at the
#       end counts as "different", so the last group is written with no extra code.
#       Writing in place is safe because a group's compressed form is never longer
#       than the group, so write never passes read.
# Learnt: Look-back variant: track window_start and close a group when current_char !=
#       window_char, with length = index - window_start. It needs a copy of the
#       write code after the loop for the last group, so look-ahead is tidier.
# Time: O(n)   Space: O(1)

class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        write = 0
        cnt = 1
        for read in range(n):
            if ((read + 1 < n) and (chars[read] == chars[read + 1])):
                cnt += 1
            else:
                chars[write] = chars[read]
                write += 1
                if (cnt > 1):
                    for d in str(cnt):
                        chars[write] = d
                        write += 1
                cnt = 1
        return write
