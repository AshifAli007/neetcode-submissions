class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        adjList = defaultdict(list)

        for a, b in edges:
            adjList[a].append(b)
            adjList[b].append(a)
        
        visited = set()
        def dfs(tree):
            visited.add(tree)
            for nei in adjList[tree]:
                if nei not in visited:
                    dfs(nei)
        
        dfs(0)

        return len(visited) == n
