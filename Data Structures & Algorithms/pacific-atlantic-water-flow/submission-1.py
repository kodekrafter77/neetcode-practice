from collections import deque


class Solution:
    DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        
        rows, cols = len(heights), len(heights[0])
        
        pacific = self.bfs(
            heights,
            [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        )

        atlantic = self.bfs(
            heights,
            [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]
        )

        return list(pacific & atlantic)

        # return [
        #     [r, c]
        #     for r in range(rows)
        #     for c in range(cols)
        #     if (r, c) in pacific and (r, c) in atlantic
        # ]

    def bfs(self, heights, sources):
        rows, cols = len(heights), len(heights[0])
        visited = set()
        q = deque()

        for r, c in sources:
            if (r, c) not in visited:
                visited.add((r, c))
                q.append((r, c))

        while q:
            r, c = q.popleft()
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and heights[nr][nc] >= heights[r][c]
                ):
                    visited.add((nr, nc))
                    q.append((nr, nc))

        return visited
