# 872. Leaf-Similar Trees
# https://leetcode.com/problems/leaf-similar-trees/
# Idea: collect each tree's leaf values in left-to-right order with a DFS that visits left
#       before right, then compare the two lists. A nested helper leaves(node, out) adds
#       to the list it's given: return on None, append node.val if the node is a leaf
#       (no left and no right child), then recurse left, then right. Return l1 == l2.
# Note: after appending a leaf, the two recursive calls get None and return straight away.
#       Adding `return` after the append skips those two calls, but it works either way.
# Learnt: Possible improvement: go through both trees at once with generators (yield) and
#       stop at the first leaf that differs.
# Time: O(n1 + n2)   Space: O(n1 + n2) for the leaf lists + O(h) recursion

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def leaves(node, out):
            if node is None:
                return
            if ((node.left is None) and (node.right is None)):
                out.append(node.val)
            leaves(node.left, out)
            leaves(node.right, out)
        l1 = []
        l2 = []
        leaves(root1, l1)
        leaves(root2, l2)
        return l1 == l2
