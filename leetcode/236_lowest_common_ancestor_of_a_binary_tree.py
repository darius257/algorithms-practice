# 236. Lowest Common Ancestor of a Binary Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
# Idea: post-order DFS. Each call searches its subtree and returns what it found: a node, or
#       None if neither p nor q is there.
#         root is None, p or q  -> return root straight away
#         both sides found one  -> p and q are on different sides, so root is the LCA
#         only one side found   -> pass that result up
#         neither side found    -> return None (covered by `return right`)
# Note: if p is an ancestor of q, the search stops at p and never sees q. That's fine: both
#       nodes are guaranteed to exist, so if the other side returns None, q must be below p,
#       and p is the LCA.
# Time: O(n)   Space: O(h) recursion (h = tree height)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root is None or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)

        if left and right:
            return root
        elif left:
            return left
        return right
