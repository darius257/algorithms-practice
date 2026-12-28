# 1926. Nearest Exit from Entrance in Maze
# https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/
# Idea: BFS from the entrance. BFS reaches all cells 1 step away, then all cells 2 steps
#       away, and so on, so the first exit found is the nearest. DFS doesn't guarantee this.
#       Each round of `while q` is one distance: steps += 1, then process exactly len(q)
#       cells (same level pattern as 104). For each of the 4 neighbours:
#         outside the maze, a wall, or visited -> skip
#         on the border                        -> return steps
#         otherwise                            -> mark as visited and add to the queue
#       If the queue runs out, no exit can be reached, so return -1.
# Note: (1) steps goes up once per level, not once per cell.
#       (2) check the bounds BEFORE reading maze[r][c]. Negative indexes don't raise an error
#       in Python: maze[-1] is the last row, so the path would wrap around the maze.
#       (3) the border is all four edges: row 0, row m - 1, column 0, column n - 1.
#       (4) marking the entrance as visited at the start stops it counting as an exit.
#       (5) entrance is a list, and lists can't go in a set, so convert it to a tuple.
# Learnt: loop over [(-1, 0), (1, 0), (0, -1), (0, 1)] as (dr, dc) to visit the 4 neighbours,
#       instead of writing 4 separate blocks. This works for most grid problems.
# Time: O(m * n), each cell enters the queue at most once   Space: O(m * n)

class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        start = (entrance[0], entrance[1])
        q = deque([start])
        visited = {start}
        steps = 0
        while q:
            steps += 1
            for _ in range(len(q)):
                row, col = q.popleft()
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    r, c = row + dr, col + dc
                    if not (0 <= r < m and 0 <= c < n):
                        continue
                    if maze[r][c] == '+' or (r, c) in visited:
                        continue
                    if r == 0 or r == m - 1 or c == 0 or c == n - 1:
                        return steps
                    visited.add((r, c))
                    q.append((r, c))
        return -1