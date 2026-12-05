# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxDepth = 0
        def dfs(tree):
            nonlocal maxDepth
            if not tree:
                return 0
            
            left = dfs(tree.left)
            right = dfs(tree.right)
            maxDepth = max(maxDepth, left + right)

            return 1 + max(left, right)

        dfs(root)
        return  maxDepth