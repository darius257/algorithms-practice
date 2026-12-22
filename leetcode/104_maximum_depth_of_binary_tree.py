# 104. Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Idea 1 (recursion / DFS): depth(node) = 1 + max(depth(left), depth(right)), and an empty
#       tree (None) has depth 0. The None base case covers leaves and missing children,
#       so no separate leaf check is needed.
# Idea 2 (BFS, level order): the queue holds one level at a time. Start with q = deque([root]),
#       a queue containing just the root node. For each level: ans += 1, then pop exactly
#       len(q) nodes (range(len(q)) is worked out once, before children are added) and
#       append their children, which make up the next level. ans ends as the number of levels.
# Time: O(n) for both   Space: O(h) recursion (h = tree height), O(w) BFS (w = widest level)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        #Using recursion
        # if root is None:
        #     return 0
        # return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

        #using BFS
        if root is None:
            return 0
        q = deque([root])
        ans = 0
        while q:
            ans += 1
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return ans
