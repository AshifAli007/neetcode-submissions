# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None:
            return head
        
        current = head
        i = 0
        j = head
        prev = None
        while current:
            current = current.next
            i += 1
            if i > n:
                prev = j
                j = j.next
        
        if prev is None:
            head = head.next
            return head
        
        prev.next = j.next

        return head
        