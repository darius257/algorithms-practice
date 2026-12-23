# 437. Path Sum III
# https://leetcode.com/problems/path-sum-iii/
# Idea: prefix sums + hash map + backtracking. currsum = total from the root down to this
#       node. A path ending here sums to currsum - (total at some node above), so I need a
#       total above me equal to currsum - targetSum. count[x] = how many places above me on
#       the current path have total x, so one lookup gives the number of valid paths ending
#       at this node.
#       At each node: update currsum, look up count[currsum - targetSum], add my total to
#       count, recurse left and right, then remove my total (count[currsum] -= 1).
# Note: (1) start with {0: 1} (the total before any node) so paths starting at the root count.
#       (2) look up BEFORE adding my own total, otherwise targetSum = 0 matches an empty path.
#       (3) the -= 1 stops a node in one branch from matching totals in another branch.
#       (4) store counts, not just seen / not seen: the same total can appear twice on a path
#       (negatives or zeros), and each one is a separate valid path.
# Time: O(n)   Space: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        count = {0: 1}

        def dfs(node, currsum):
            if node is None:
                return 0
            currsum += node.val
            res = count.get(currsum - targetSum, 0)
            count[currsum] = count.get(currsum, 0) + 1
            res += dfs(node.left, currsum) + dfs(node.right, currsum)
            count[currsum] -= 1
            return res
        return dfs(root, 0)