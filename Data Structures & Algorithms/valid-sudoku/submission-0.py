from collections import defaultdict


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not board:
            return False
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                t = board[r][c]
                if t == ".":
                    continue
                if t in rows[r] or t in cols[c] or t in boxes[(r // 3, c // 3)]:
                    return False
                rows[r].add(t)
                cols[c].add(t)
                boxes[(r // 3, c // 3)].add(t)
    
        return True
