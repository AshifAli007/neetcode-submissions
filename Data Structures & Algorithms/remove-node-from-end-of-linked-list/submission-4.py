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

        index = length - n
        i = 0
        if index == 0:
            head = head.next
            return head
        
        prev = None
        curr = head
        while curr:
            if i == index:
                prev.next = prev.next.next
                return head
            else:
                prev = curr
                curr = curr.next

            i += 1
        return head
