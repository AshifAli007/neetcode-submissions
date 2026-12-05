# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        isValid = True

        def dfs(tree, low, high):
            nonlocal isValid
            if not tree:
                return

            if tree.val <= low or tree.val >= high:
                isValid = False

            if tree.left and tree.left.val >= tree.val:
                isValid = False
    
            if tree.right and tree.right.val <= tree.val:
                isValid = False

            
            dfs(tree.left, low, tree.val)
            dfs(tree.right, tree.val, high)
        
        dfs(root,float('-inf'), float('inf'))
        return isValid