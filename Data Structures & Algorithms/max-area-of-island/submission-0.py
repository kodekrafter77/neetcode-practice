from collections import deque


class Solution:
    def maxAreaOfIsland(self, grid):
        rows, cols = len(grid), len(grid[0])
        visited = set()
        max_area = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    # start a fresh BFS for this island
                    visited.add((r, c))
                    q = deque([(r, c)])
                    curr_area = 1
                    while q:
                        cr, cc = q.popleft()
                        for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < rows and 0 <= nc < cols \
                            and grid[nr][nc] == 1 and (nr, nc) not in visited:
                                visited.add((nr, nc))   # mark on push
                                q.append((nr, nc))
                                curr_area += 1
                    max_area = max(max_area, curr_area)  # update per island
        return max_area
    