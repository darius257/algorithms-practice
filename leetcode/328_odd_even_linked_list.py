# 328. Odd Even Linked List
# https://leetcode.com/problems/odd-even-linked-list/
# Idea: relink in place with two pointers, odd (starts at head) and even (starts at head.next),
#       and save evenhead = the first even node. Each step, odd jumps over even
#       (odd.next = even.next, odd = odd.next), then even jumps over the new odd
#       (even.next = odd.next, even = even.next). That threads two separate chains through
#       the same nodes. Finally attach the even chain after the last odd node:
#       odd.next = evenhead.
# Note: loop while even and even.next. Because even is always one node ahead of odd,
#       this stops with odd on the last odd node. The even chain ends with None by
#       itself, since its last node either was the list's last node or got
#       even.next = odd.next = None. Empty or 1-node lists are returned as they are.
# Time: O(n)   Space: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        odd = head
        even = odd.next
        evenhead = even
        while even and even.next:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next
        odd.next = evenhead
        return head
