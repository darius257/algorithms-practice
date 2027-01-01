# 1466. Reorder Routes to Make All Paths Lead to the City Zero
# https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/
# Idea: BFS outward from city 0. A road is correct if it points back towards the city I came
#       from, so count the roads that point away from it.
#       Build an adjacency list first. For each road a -> b, store it both ways:
#         graph[a].append((b, 1))   going a to b follows the road, away from 0: reverse it
#         graph[b].append((a, 0))   going b to a is against the road: already correct
#       Then for each unvisited neighbour: changes += cost, mark it, enqueue it.
# Note: (1) only the number of changes is needed, so no edge is actually reversed.
#       (2) roads are stored both ways so the BFS can reach every city whichever way they
#       point. visited makes sure each road is only counted once, going outward from 0.
#       (3) no level loop is needed, because the distance from 0 doesn't matter. DFS works too.
# Time: O(n)   Space: O(n)

class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        if not connections:
            return 0
        graph = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        q = deque([0])
        visited = {0}
        changes = 0

        while q:
            city = q.popleft()
            for neighbour, cost in graph[city]:
                if neighbour not in visited:
                    changes += cost
                    visited.add(neighbour)
                    q.append(neighbour)
        return changes