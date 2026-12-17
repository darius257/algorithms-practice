# 735. Asteroid Collision
# https://leetcode.com/problems/asteroid-collision/
# Idea: stack, scanning left to right. A collision only happens when the top of the stack
#       moves right (> 0) and the current asteroid moves left (< 0). While that holds,
#       compare sizes with res = n + final[-1]:
#         res < 0  -> the top explodes: pop it, and n keeps fighting the next top
#         res == 0 -> both explode: pop and break
#         res > 0  -> n explodes: break
#       If the loop ends without a break (stack empty, top negative, or n positive),
#       n survives, so append it.
# Note: my first idea was to scan right to left and jump a pointer past destroyed
#       asteroids. It fails because several negatives can wait behind each other (e.g.
#       [2, -1, -5]: -1 dies to 2, then -5 still has to fight 2), so they need a stack.
#       Fixing that gives this same algorithm mirrored, and it's no faster: both are
#       O(n), since every destroyed asteroid still has to be compared once.
# Time: O(n)   Space: O(n)

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        final = []
        for n in asteroids:
            while final and n < 0 and final[-1] > 0:
                res = n + final[-1]
                if res < 0:
                    final.pop()
                elif res == 0:
                    final.pop()
                    break
                else:
                    break
            else:
                final.append(n)
        return final
