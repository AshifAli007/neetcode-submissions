# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head == None:
            return head
        
        prev = None
        current = head
        tmp = None
        
        while current:
            tmp = current.next
            current.next = prev
            prev = current
            current = tmp
            
        
        current = prev
        
        length = 0
        if n == 1:
            current = current.next
            head = current
        else:
            prev = None
            temp = current
            for i in range(n-1):
                prev = temp
                temp = temp.next

            
            if temp is not None:
                prev.next = temp.next


        prev = None
        # current = head
        tmp = None
        

        while current:
            tmp = current.next
            current.next = prev
            prev = current
            current = tmp
        
        head = prev

        return head
