# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow = head
        fast = head
        for i in range(n):
            fast = fast.next

        if fast is None:
            head = head.next
            return head

        curr = head
        while fast.next:
            fast = fast.next
            slow = slow.next
        
        print(slow.val)
        slow.next = slow.next.next
        
        return head

