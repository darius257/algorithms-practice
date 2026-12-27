# 841. Keys and Rooms
# https://leetcode.com/problems/keys-and-rooms/
# Idea: graph traversal. Rooms are the nodes, and keys are the edges to other rooms. Start
#       with room 0 in both visited (a set) and to_visit (a stack). Pop a room, and for each
#       key in it that isn't in visited, mark that room and add it to to_visit. When
#       to_visit is empty, every reachable room is in visited, so return
#       len(visited) == len(rooms).
# Note: mark a room when ADDING it to to_visit, not when popping it. Otherwise the same room
#       can be added twice before it's visited (e.g. two rooms both hold key 2).
#       Unlike trees, a graph can lead back to the same node, so visited is needed to avoid
#       looping forever.
# Time: O(n + k), n = rooms, k = total number of keys   Space: O(n)

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited = {0}
        to_visit = [0]
        while (to_visit):
            access = to_visit.pop()
            for key in rooms[access]:
                if key not in visited:
                    visited.add(key)
                    to_visit.append(key)
        return len(visited) == len(rooms)