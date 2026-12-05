# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        ans = []
        def dfs(tree, maxSoFar):
            if not tree:
                return

            if tree.val>= maxSoFar:
                ans.append(tree.val)

            maxSoFar = max(maxSoFar, tree.val)
            dfs(tree.left, maxSoFar)
            dfs(tree.right, maxSoFar)
            

        dfs(root, float('-inf'))
        return len(ans)