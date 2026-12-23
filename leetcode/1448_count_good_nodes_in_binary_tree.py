# 1448. Count Good Nodes in Binary Tree
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/
# Idea: pre-order DFS, passing max_so_far (the largest value on the path from root to here)
#       down as a parameter. A node is good if node.val >= max_so_far (equal counts, since
#       the rule is "no node GREATER than X"). If it's good, it becomes the new max for its
#       children. Each call returns (1 if good else 0) + count(left) + count(right).
#       Start with max_so_far = root.val so the root always counts.
# Note: passing max_so_far as a parameter gives each call its own copy, so a large value
#       in one subtree never affects a sibling subtree, and no backtracking is needed.
# Time: O(n)   Space: O(h) recursion (h = tree height)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def pre_order(node, max_so_far):
            if node is None:
                return 0
            if node.val >= max_so_far:
                max_so_far = node.val
                return 1 + pre_order(node.left, max_so_far) + pre_order(node.right, max_so_far)
            return pre_order(node.left, max_so_far) + pre_order(node.right, max_so_far)
        cnt = pre_order(root, root.val)
        return cnt
