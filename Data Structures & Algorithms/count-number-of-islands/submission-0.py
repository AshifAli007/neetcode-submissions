class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c):
            # 1. out of bounds, or not land, or already seen: stop
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] != "1":
                return
            grid[r][c] = "#"           # 2. mark visited (in place)
            for dr, dc in directions:   # 3. visit the 4 neighbors
                dfs(r + dr, c + dc)

        count = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":   # a new, untouched island
                    dfs(r, c)           # sink the whole island
                    count += 1
        
        return count