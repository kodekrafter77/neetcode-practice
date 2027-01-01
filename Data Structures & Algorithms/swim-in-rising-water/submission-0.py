from heapq import heappush, heappop


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
       n = len(grid)
       visited = {(0, 0)}
          # water level, row, col
       heap = [(grid[0][0], 0, 0)]
       res = 0

       while heap:
            l, r, c = heappop(heap)
            res = max(res, l)
            if r == n - 1 and c == n - 1:
                return res
            
            for nr, nc in [(r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1)]:
                if nr < 0 or nr >= n or nc < 0 or nc >= n or (nr, nc) in visited:
                    continue
                heappush(heap, (grid[nr][nc], nr, nc))
                visited.add((nr, nc))
