# 933. Number of Recent Calls
# https://leetcode.com/problems/number-of-recent-calls/
# Idea: queue of request times. t always increases, so requests arrive in time order and
#       the oldest is always at the front. On each ping(t): append t to the back, then
#       popleft() from the front while front < t - 3000 (too old for the window).
#       Everything left is in [t - 3000, t], so return len(queue).
# Note: self.requests[0] is safe with no empty check, because t was just appended and is
#       never older than t - 3000. Use `while`, not `if`, since several requests may
#       expire in one call.
# Time: O(1) amortized per ping (each time is added once and removed once)
# Space: O(W), W = requests in the window (at most 3001, since t strictly increases)

from collections import deque
class RecentCounter:

    def __init__(self):
        self.requests = deque()
        

    def ping(self, t: int) -> int:
        self.requests.append(t)
        while self.requests[0] < t - 3000:
            self.requests.popleft()
        return len(self.requests)
        


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)