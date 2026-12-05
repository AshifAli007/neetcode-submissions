# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = {}
        current = head
        while current:
            if visited.get(current.val, False):
                print(visited, current.val)
                return True
            else:
                visited[current.val] = True
            
            current = current.next
            
        print(visited)
        return False