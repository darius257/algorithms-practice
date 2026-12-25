# 700. Search in a Binary Search Tree
# https://leetcode.com/problems/search-in-a-binary-search-tree/
# Idea: use the BST property: everything in the left subtree is smaller than the node, and
#       everything in the right subtree is larger. So only one side ever needs searching,
#       like binary search on a sorted array.
#         root is None    -> not found, return None
#         root.val == val -> return root (a node already carries its whole subtree)
#         root.val > val  -> search left
#         root.val < val  -> search right
# Time: O(h), h = tree height (O(log n) if balanced, O(n) worst case)
# Space: O(h) recursion (a while loop version would be O(1))

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root is None:
            return None
        if root.val == val:
            return root
        elif root.val > val:
            return self.searchBST(root.left, val)
        else:
            return self.searchBST(root.right, val)