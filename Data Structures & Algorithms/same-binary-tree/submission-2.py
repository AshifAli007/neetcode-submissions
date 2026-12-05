# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def isSame(tree1, tree2):
            if not tree1 and not tree2:
                return True
            
            if tree1 and tree2 and tree1.val == tree2.val:
                return isSame(tree1.left, tree2.left) and isSame(tree1.right, tree2.right)
            return False
            
        return isSame(p, q)
