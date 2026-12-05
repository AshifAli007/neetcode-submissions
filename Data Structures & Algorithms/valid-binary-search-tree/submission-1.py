# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        ans = []
        flag = True
        def bst(tree):
            nonlocal flag
            if tree is None:
                return
            
            print(tree.val, tree.left and tree.left.val,tree.right and tree.right.val)
            if tree.left and tree.left.val >= tree.val:
                print("insde here")
                flag = False
            
            if tree.right and tree.right.val <= tree.val:
                flag = False
            bst(tree.left)
            bst(tree.right)

        bst(root)
        print(flag)
        return flag

        