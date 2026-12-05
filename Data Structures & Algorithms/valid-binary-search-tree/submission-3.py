# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        isValid = True

        def dfs(tree):
            nonlocal isValid
            if not tree:
                return
            if tree.left and tree.left.val >= tree.val:
                isValid = False
            
            if tree.right and tree.right.val <= tree.val:
                isValid = False

            
            dfs(tree.left)
            dfs(tree.right)
        
        dfs(root)
        return isValid