# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        total_list = temp = ListNode()

        carry = 0

        while l1 or l2 or carry:

            total = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry = total // 10
            digit = total % 10

            total_list.next = ListNode(digit)
            total_list = total_list.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return temp.next


        