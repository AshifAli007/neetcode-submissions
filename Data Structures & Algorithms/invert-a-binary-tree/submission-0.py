# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def invert(tree):
            if tree is None:
                return
            
            invert(tree.left)
            invert(tree.right)
            if tree.left or tree.right:
                temp = tree.left
                tree.left = tree.right
                tree.right = temp
            
        invert(root)

        return root