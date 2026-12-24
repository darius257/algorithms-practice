# 1372. Longest ZigZag Path in a Binary Tree
# https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/
# Idea: pre-order DFS, passing down the direction I moved to reach this node and the zigzag
#       length so far. For each child:
#         direction changes -> the zigzag continues, length + 1
#         same direction    -> the zigzag breaks, restart from the current node, length 1
#       Update best at every node, because the longest path can end anywhere.
# Note: (1) a restart gives length 1, not 0, because moving to the child is already one move.
#       (2) restarting covers "start at any node", so no separate DFS from each node is needed.
#       (3) the root starts with length 0 and either direction: both children get length 1.
#       (4) update best AFTER the None check. length already counts the move into this node,
#       so updating at None would count a move that never happened.
# Time: O(n)   Space: O(h) recursion (h = tree height)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        best = 0

        def maxZigZag(node, direction, length):
            nonlocal best
            if node is None:
                return
            best = max(best, length)

            if direction == 'L':
                maxZigZag(node.left, 'L', 1)
                maxZigZag(node.right, 'R', length + 1)
            else:
                maxZigZag(node.left, 'L', length + 1)
                maxZigZag(node.right, 'R', 1)
        maxZigZag(root, "L", 0)
        return best

