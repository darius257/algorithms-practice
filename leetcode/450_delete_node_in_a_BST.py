# 450. Delete Node in a BST
# https://leetcode.com/problems/delete-node-in-a-bst/
# Idea: each call returns what should now be in that position, and the parent saves it with
#       root.left = self.deleteNode(root.left, key), so nodes get relinked automatically.
#       Search like 700 (key smaller -> left, key larger -> right). Once found:
#         no left child  -> return root.right (also covers a leaf, since that's None)
#         no right child -> return root.left
#         both children  -> copy in the smallest value of the right subtree (go right once,
#                           then left until there's no left child), then delete that value
#                           from the right subtree
# Note: the smallest value on the right fits because it's larger than everything on the left
#       and smaller than everything else on the right. That node has no left child, so the
#       second delete always hits the simple `return root.right` case.
# Time: O(h), h = tree height   Space: O(h) recursion

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            newnode = root.right
            while newnode.left:
                newnode = newnode.left
            root.val = newnode.val
            root.right = self.deleteNode(root.right, newnode.val)
        return root
