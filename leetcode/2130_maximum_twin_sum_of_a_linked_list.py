# 2130. Maximum Twin Sum of a Linked List
# https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/
# Idea: twin pairs are (first, last), (second, second-last), ..., so walk inward from both
#       ends at once. A singly linked list can't go backwards, so:
#         1. find the middle with slow/fast pointers (slow lands on the second middle, n/2)
#         2. reverse the second half starting from slow (the 206 pattern), so prev becomes
#            the last node and the second half now points back towards the middle
#         3. walk head (from the front) and prev (from the back) together, track the
#            largest head.val + prev.val
# Note: the loop stops when prev is None. The first half still links into the old middle
#       node, so head's chain is one node longer, but prev's chain has exactly n/2 nodes.
#       This modifies the input list; reverse the second half again if it must be kept.
# Learnt: Alternative: copy the values into a Python list and use two pointers, which is
#       simpler but O(n) extra space.
# Time: O(n)   Space: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        curr = slow
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        max = float('-inf')
        while head and prev:
            new = head.val + prev.val
            if (new > max):
                max = new
            head = head.next
            prev = prev.next
        return max
