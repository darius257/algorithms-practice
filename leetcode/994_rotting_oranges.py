# 994. Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/
# Idea: multi-source BFS. All rotten oranges spread at the same time, so put every 2 in the
#       queue before the BFS starts. Each level is one minute (same level pattern as 1926).
#       First loop over the grid: add each 2 to the queue and count the fresh oranges.
#       BFS: for each fresh neighbour, set it to 2, fresh -= 1, and add it to the queue.
#       At the end, return minutes if fresh == 0, else -1 (some orange can't be reached).
# Note: (1) the loop needs both conditions, `while fresh and q`. Without fresh, the last
#       oranges get an extra round and minutes is 1 too high. Without q, an unreachable
#       orange makes it loop forever.
#       (2) no visited set is needed: setting a cell to 2 means it won't be added again.
#       (3) if there are no fresh oranges at the start, the loop never runs and it returns 0.
# Time: O(m * n)   Space: O(m * n)

from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i, j))
        minutes = 0
        while fresh and q:
            minutes += 1
            for _ in range(len(q)):
                row, col = q.popleft()
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    r, c = row + dr, col + dc
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        q.append((r, c))
        return minutes if fresh == 0 else -1