# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        counter = head
        while counter != None:
            count += 1
            counter = counter.next

        prev, curr = None, head
        for i in range(count - n):
            prev = curr
            curr = curr.next
        
        if prev != None:
            prev.next = curr.next
            return head
        else:
            return head.next