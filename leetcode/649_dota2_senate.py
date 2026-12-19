# 649. Dota2 Senate
# https://leetcode.com/problems/dota2-senate/
# Idea: greedy + simulation with two queues. Best strategy: each senator bans the next
#       opposing senator who would act, i.e. the head of the opposing queue. Store each
#       party's senator indices in its own deque. Each step, pop both fronts: the
#       smaller index acts first, so it bans the other one (which isn't put back) and
#       re-joins its queue as index + n for the next round. When one queue is empty,
#       the party with the non-empty queue wins.
# Time: O(n), since each comparison bans one senator   Space: O(n)

from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant = deque()
        dire = deque()
        for i, c in enumerate(senate):
            if c == "R":
                radiant.append(i)
            else:
                dire.append(i)
        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)
        return "Radiant" if radiant else "Dire"
