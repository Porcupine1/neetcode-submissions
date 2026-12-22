# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1

        if length == n:
            return head.next

        prev = None
        curr = head
        stop = length - n
        while stop > 0 and curr:
            stop -= 1
            prev = curr
            curr = curr.next
        
        prev.next = curr.next
        
        return head
        
