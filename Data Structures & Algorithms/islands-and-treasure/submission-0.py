from collections import deque
from typing import List


class Solution:
    INF = (2 ** 31) - 1

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        q = deque()

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))
    
        dist = 0
        while q:
            for _ in range(len(q)):
                row, col = q.popleft()
                for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    r, c = row + dr, col + dc
                    if (
                        r < 0 or r >= rows
                        or c < 0 or c >= cols
                        or grid[r][c] != self.INF
                    ):
                        continue

                    grid[r][c] = dist + 1
                    q.append((r, c))

            dist += 1  
