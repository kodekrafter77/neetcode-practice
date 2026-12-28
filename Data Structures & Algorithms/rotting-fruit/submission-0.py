from collections import deque


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        q = deque()
        fresh_oranges = 0

        # Collect rotten oranges
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh_oranges += 1

        
        time = 0

        while fresh_oranges>0 and q:
            n = len(q)

            for _ in range(n):
                r, c = q.popleft()
                for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nr >= rows 
                        or nc < 0 or nc >= cols 
                        or grid[nr][nc] != 1):
                            continue
                    fresh_oranges -= 1
                    grid[nr][nc] = 2 # make it rotten
                    q.append((nr, nc))
            time += 1
        return time if fresh_oranges == 0 else -1