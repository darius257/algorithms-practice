# 547. Number of Provinces
# https://leetcode.com/problems/number-of-provinces/
# Idea: count connected components in a graph. One DFS from a city reaches every city in its
#       province and nothing outside it, so the number of times a DFS has to be started is
#       the number of provinces.
#       Outer loop: go through every city. If it isn't visited, provinces += 1 and start a
#       DFS from it. Inner loop: the same stack DFS as 841, marking every city it reaches.
#       Cities already visited are skipped, so no "are all nodes visited?" check is needed.
# Note: (1) the input is an adjacency matrix: isConnected[curr] is a row of 0s and 1s, and
#       the index j is the city. In 841 each row was a list of the neighbours themselves.
#       (2) use isConnected[curr][j], not [city][j]. city is where the DFS started, curr is
#       where it is now. Using city would miss indirect connections.
#       (3) create visited once, before the outer loop, but a new to_visit for each DFS.
# Time: O(n^2), since each city's row is read once   Space: O(n)

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = set()
        provinces = 0
        for city in range(n):
            if city not in visited:
                provinces += 1
                visited.add(city)
                to_visit = [city]
                while to_visit:
                    curr = to_visit.pop()
                    for j in range(n):
                        if isConnected[curr][j] == 1 and j not in visited:
                            visited.add(j)
                            to_visit.append(j)
        return provinces