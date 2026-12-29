from collections import deque
from typing import List

class Solution:
    DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        q = deque()

        # Seeds: border 'O's -> mark 'V' at enqueue time
        for r in range(rows):
            for c in range(cols):
                if (r == 0 or r == rows - 1 or
                        c == 0 or c == cols - 1) and board[r][c] == 'O':
                    board[r][c] = 'V'
                    q.append((r, c))

        # BFS flood fill: any 'O' reachable from border is safe
        while q:
            r, c = q.popleft()
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols or board[nr][nc] != 'O':
                    continue
                board[nr][nc] = 'V'
                q.append((nr, nc))

        # Remaining 'O's are surrounded -> capture
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'

        # Restore safe cells
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'V':
                    board[r][c] = 'O'