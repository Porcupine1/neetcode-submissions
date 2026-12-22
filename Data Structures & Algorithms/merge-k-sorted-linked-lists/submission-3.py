import heapq
from itertools import count

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        counter = count()
        hp = []


        for el in lists:
            if el:
                heapq.heappush(hp, (el.val, next(counter), el))
        
        curr = dummy
        while hp:
            _, _, curr.next = heapq.heappop(hp)
            curr = curr.next
            if curr.next:
                heapq.heappush(hp, (curr.next.val, next(counter), curr.next))

        return dummy.next