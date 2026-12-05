"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        old_to_new = defaultdict()
        head = node
        if not node:
            return None

        def dfs(node):
            if node in old_to_new:
                return old_to_new[node]
            
            copy = Node(node.val)
            old_to_new[node] = copy
            neighbors = []
            for nei in node.neighbors:
                neighbors.append(dfs(nei))
            
            copy.neighbors = neighbors
            return copy
            
        dfs(node)
        return old_to_new[head]
        
