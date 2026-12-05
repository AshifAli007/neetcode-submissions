class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows, cols = len(heights), len(heights[0])
        directions = ([0, 1], (0, -1), (1, 0), (-1, 0))

        def dfs(r, c, visited):
            if (r, c) in visited:
                return
            
            visited.add((r, c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, visited)



        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows-1, c, atlantic)
        
        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols-1, atlantic)

        
        print(list(pacific.intersection(atlantic)))
        return list(pacific.intersection(atlantic))

