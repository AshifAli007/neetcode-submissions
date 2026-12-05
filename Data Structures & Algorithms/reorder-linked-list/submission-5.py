# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []

        curr = head

        while curr:
            arr.append(curr.val)
            curr = curr.next
        
        left = 0
        right = len(arr) - 1
        dummy = node = ListNode()
        i = 0
        while left <= right:
            newNode = ListNode()
            if i % 2 == 0:
                newNode.val = arr[left]
                left += 1
            else:
                newNode.val = arr[right]
                right -= 1

            node.next = newNode
            print(newNode.val)
            node = node.next
            i += 1

        head = dummy.next
            
