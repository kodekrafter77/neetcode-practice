from collections import deque


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row, col):
            if row < 0 or row >= rows or col < 0 or col >= cols or grid[row][col] != '1':
                return
            grid[row][col] = '0'
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        
        def bfs(r, c):
            dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            q = deque([(r, c)])
            grid[r][c] = '0'
            while q:
                row, col = q.popleft()
                for dr, dc in dirs:
                    nr = row + dr
                    nc = col + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >=cols or grid[nr][nc] != '1':
                        continue
                    grid[nr][nc] = '0'
                    q.append([nr, nc])

            
        
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    bfs(r, c)
                    count += 1
        return count

            