# 1071. Greatest Common Divisor of Strings
# https://leetcode.com/problems/greatest-common-divisor-of-strings/
# Idea: take the shorter string and try its prefixes from longest to shortest. A prefix length
#       is a candidate only if it divides both len(str1) and len(str2). Return the first prefix
#       that rebuilds both strings when repeated, otherwise "".
# Learnt: only the prefix of length g = gcd(len1, len2) needs checking. If any divisor t of
#       length d works, then d divides g, so the length-g prefix is t repeated g/d times, and
#       that also divides both strings. So if length g fails, every shorter length fails too.
#       Optimal: if str1 + str2 != str2 + str1 return "", else return str1[:g].
# Time: O((n + m) * k), k = number of common divisors of the lengths   Space: O(n + m)

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str1) > len(str2):
            x = str2
        else:
            x = str1
        for i in range(len(x), -1, -1):
            if (i == 0):
                return ""
            if ((len(str1) % i == 0) and (len(str2) % i == 0)):
                y = x[:i]
                a = y * (len(str1) // i)
                b = y * (len(str2) // i)
                if ((str1 == a) and (str2 == b)):
                    return y
            