# 206. Reverse Linked List
# https://leetcode.com/problems/reverse-linked-list/
# Idea: go through the list once and turn each arrow around, using three pointers:
#       prev (the node curr should now point to, starting as None because the old head
#       becomes the tail), curr (the node being reversed), and next (the rest of the list).
#       Each step: save next = curr.next, then curr.next = prev, then prev = curr, then
#       curr = next. When curr is None, prev is on the old last node, which is the new
#       head, so return prev.
# Note: save curr.next BEFORE reversing it, otherwise the link to the rest of the list
#       is lost (same trap as tmp.next = None in 328). An empty list works automatically.
#       Calling the variable `next` hides Python's built-in next(), so nxt is a safer name.
# Learnt: the "save next, reverse the pointer, move both forward" pattern is used in many
#       linked-list problems (e.g. reversing half the list in 2130). A recursive version
#       exists, but it uses O(n) call-stack space.
# Time: O(n)   Space: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
