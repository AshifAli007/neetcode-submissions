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
            length += 1
            curr = curr.next

        # print(length)

        i = 0
        prev = None
        curr = head
        next_node = curr.next

        if length == 1:
            head = None
            return head

        while i < length - n:
            # print(i)
            i += 1
            
            prev = curr
            curr = curr.next
            next_node = curr.next
        
        prev.next = prev.next.next
        return head
        # print(prev.val)

        