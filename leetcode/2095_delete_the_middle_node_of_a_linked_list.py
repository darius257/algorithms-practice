# 2095. Delete the Middle Node of a Linked List
# https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/
# Idea: slow/fast pointers (tortoise and hare) in one pass. To delete a node you must stand
#       on the node BEFORE it, so start fast two nodes ahead (head.next.next). slow moves 1
#       step and fast moves 2, so slow stops one node before the middle. Then
#       slow.next = slow.next.next skips the middle node.
# Note: n = 1 is the only special case. The middle is the head itself, with no node before
#       it, so return None (empty list). For n >= 2 there's always a node before the middle.
# Time: O(n), one pass   Space: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head.next is None:
            return None
        slow = head
        fast = head.next.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        slow.next = slow.next.next
        return head
