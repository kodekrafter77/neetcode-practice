class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        solutions = []
        cols, diag, anti = set(), set(), set()
        cols_used = []

        def place(row):
            if row == n:
                board = []
                for r in range(n):
                    row_str = ['.'] * n
                    row_str[cols_used[r]] = 'Q'
                    board.append(''.join(row_str))
                solutions.append(board)
                return
            for c in range(n):
                if c in cols or (row - c) in diag or (row + c) in anti:
                    continue
                cols.add(c); diag.add(row - c); anti.add(row + c)
                cols_used.append(c)
                place(row + 1)
                cols.remove(c); diag.remove(row - c); anti.remove(row + c)
                cols_used.pop()

        place(0)
        return solutions