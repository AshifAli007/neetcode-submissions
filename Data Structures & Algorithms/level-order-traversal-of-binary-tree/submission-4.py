# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = defaultdict(list)
        def lvlOrder(root, depth):
            if not root:
                return
            
            ans[depth].append(root.val)
            lvlOrder(root.left, depth+1)
            lvlOrder(root.right, depth+1)

        lvlOrder(root, 0)
        return list(ans.values())