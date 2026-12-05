# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = k
        res = root.val

        def kthSmall(tree):
            nonlocal cnt, res
            if not tree:
                return
            
            kthSmall(tree.left)
            cnt -= 1
            if cnt == 0:
                res = tree.val
                return
            kthSmall(tree.right)
        
        kthSmall(root)
        return res
        