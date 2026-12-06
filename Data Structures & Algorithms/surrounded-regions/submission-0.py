class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows, cols = len(board), len(board[0])
        visited = set()
        def dfs(r, c):
            if (r,c) in visited:
                return
            
            board[r][c] = 'T'
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 'O':
                    dfs(nr, nc)

        for i in range(rows):
            for j in range(cols):
                if (i == 0 or j==0 or i == rows-1 or j == cols - 1) and board[i][j] == 'O':
                    dfs(i, j)
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'T':
                    board[i][j] = 'O'
        
